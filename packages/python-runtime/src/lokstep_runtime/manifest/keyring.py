"""Pinned LokSTEP root public keys (design D5, §6.6).

A root certifies per-app signing keys. Each root is bound to its environment and to the API
origin(s) its manifests may point at, so a manifest signed by one environment's root cannot send
the runtime to another API. Released packages pin the roots of the LokSTEP instances that real
builds use. Test roots come from an override file (``LOKSTEP_RUNTIME_KEYRING``), which callers
honor only in dev mode or under the pytest plugin (``allow_override=True``); it is logged loudly.

Pinned roots
------------
``PRODUCTION_ROOTS`` holds one root: the dev LokSTEP at ``https://api.lokstep.net``, the only
instance running. Every build signed there is trusted by every app on this runtime, production
deployments included. Production LokSTEP is disabled and has no root yet; when it has one, add it
and drop the dev root in a later release.

To add a root, take its ``LOKSTEP_ROOT_KID`` and the base64 (standard, padded) raw 32-byte public
key of ``LOKSTEP_ROOT_SIGNING_KEY`` from the LokSTEP operators (never the private key), then add::

    RootEntry(
        kid="<LOKSTEP_ROOT_KID>",
        public_key_b64="<base64 of the raw 32-byte public key>",
        environment="production",
        api_origins=("https://<ENFORCEMENT_RUNTIME_API_BASE_URL origin>",),
    ),

and release a new ``runtime-v`` version. Check it against a manifest that instance really signed
before publishing: PyPI versions are permanent. To rotate, release a version listing both roots,
switch LokSTEP to the new root, then drop the old root in a later release (design §11).

Override file format::

    {"roots": [{"kid": "...", "public_key": "<b64>", "environment": "staging",
                "api_origins": ["https://staging-api.example"]}]}
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass
from pathlib import Path
from types import MappingProxyType
from typing import Any, Mapping
from urllib.parse import urlsplit

from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.manifest._encoding import decode_b64_strict, safe_repr
from lokstep_runtime.manifest.canonical import parse_strict_json

__all__ = [
    "KEYRING_ENV_VAR",
    "PRODUCTION_KEYRING",
    "PRODUCTION_ROOTS",
    "Keyring",
    "RootEntry",
    "load_keyring",
    "origin_of",
]

logger = logging.getLogger("lokstep_runtime")

KEYRING_ENV_VAR = "LOKSTEP_RUNTIME_KEYRING"
_DEFAULT_PORTS = {"http": 80, "https": 443}
_ROOT_FIELDS = {"kid", "public_key", "environment", "api_origins"}


def origin_of(url: Any) -> str:
    """
    The origin ``scheme://host[:port]`` of an http(s) URL: scheme and host lowercased, default
    port dropped. Raises ValueError for other schemes, user info, a query or fragment, a missing
    host, whitespace, control characters or an invalid port.

    LokSTEP (``configuration.origin.normalize_origin``) refuses control characters too, so it never
    signs one; the shared table in ``tests/test_origin_parity.py`` keeps the two in step.
    """
    if not isinstance(url, str) or not url:
        raise ValueError("URL must be a non-empty string")
    if any(ch.isspace() for ch in url):
        raise ValueError("URL must not contain whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in url):
        raise ValueError("URL must not contain control characters")
    parts = urlsplit(url)
    scheme = parts.scheme.lower()
    if scheme not in _DEFAULT_PORTS:
        raise ValueError(f"URL {safe_repr(url)} is not http or https")
    if "@" in parts.netloc:
        raise ValueError("URL must not carry user info")
    if parts.query or parts.fragment or url.endswith(("?", "#")):
        raise ValueError("URL must not carry a query or fragment")
    host = parts.hostname
    if not host:
        raise ValueError(f"URL {safe_repr(url)} has no host")
    try:
        port = parts.port
    except ValueError:
        raise ValueError(f"URL {safe_repr(url)} has an invalid port") from None
    if ":" in host:
        host = f"[{host}]"
    if port is None or port == _DEFAULT_PORTS[scheme]:
        return f"{scheme}://{host}"
    return f"{scheme}://{host}:{port}"


@dataclass(frozen=True)
class RootEntry:
    """One pinned root. ``api_origins`` must already be normalized origins (see ``origin_of``)."""

    kid: str
    public_key_b64: str
    environment: str
    api_origins: tuple[str, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.kid, str) or not self.kid:
            raise ValueError("root kid must be a non-empty string")
        if not isinstance(self.environment, str) or not self.environment:
            raise ValueError(f"root {safe_repr(self.kid)}: environment must be a non-empty string")
        raw = decode_b64_strict(self.public_key_b64)
        if len(raw) != 32:
            raise ValueError(f"root {safe_repr(self.kid)}: public key must be 32 raw bytes")
        if isinstance(self.api_origins, str) or not isinstance(self.api_origins, (list, tuple)):
            raise ValueError(f"root {safe_repr(self.kid)}: api_origins must be a list of origins")
        origins = tuple(self.api_origins)
        if not origins:
            raise ValueError(f"root {safe_repr(self.kid)}: api_origins must not be empty")
        for origin in origins:
            if origin_of(origin) != origin:
                raise ValueError(
                    f"root {safe_repr(self.kid)}: {safe_repr(origin)} is not a normalized origin "
                    f"(expected {safe_repr(origin_of(origin))})"
                )
        object.__setattr__(self, "api_origins", origins)
        object.__setattr__(self, "_public_key", raw)

    @property
    def public_key(self) -> bytes:
        return self._public_key  # type: ignore[attr-defined]

    def allows_origin(self, url: str) -> bool:
        """True when ``url``'s origin is one this root may sign manifests for."""
        try:
            return origin_of(url) in self.api_origins
        except ValueError:
            return False


@dataclass(frozen=True)
class Keyring:
    """The roots a runtime trusts, by kid. ``roots`` is stored as a read-only mapping."""

    roots: Mapping[str, RootEntry]

    def __post_init__(self) -> None:
        for kid, entry in self.roots.items():
            if not isinstance(entry, RootEntry):
                raise TypeError(f"keyring entry {kid!r} is not a RootEntry")
            if kid != entry.kid:
                raise ValueError(f"keyring kid {kid!r} does not match its entry {entry.kid!r}")
        object.__setattr__(self, "roots", MappingProxyType(dict(self.roots)))


# The roots released packages trust. A manifest from any other root fails KEY_CERTIFICATE_INVALID
# (fail closed). See the module docstring before adding or removing one. https origins only.
PRODUCTION_ROOTS: tuple[RootEntry, ...] = (
    # The dev LokSTEP. Its kid says "staging", but it is the k3s dev instance.
    RootEntry(
        kid="root-staging-2026",
        public_key_b64="Bl4WTEDyUz+v/eQdZRGXJqafaKK+uiavqo9H5S1hU2s=",
        environment="dev",
        api_origins=("https://api.lokstep.net",),
    ),
)

PRODUCTION_KEYRING = Keyring(roots={entry.kid: entry for entry in PRODUCTION_ROOTS})


def _override_failure(path: str, detail: str) -> ValidationFailure:
    return ValidationFailure(
        ErrorCode.KEY_CERTIFICATE_INVALID, f"keyring override {path}: {detail}"
    )


def _parse_override(path: str, raw: bytes) -> dict[str, RootEntry]:
    try:
        data = parse_strict_json(raw)
    except ValueError as error:
        raise _override_failure(path, str(error)) from None
    if not isinstance(data, dict) or set(data) != {"roots"}:
        raise _override_failure(path, 'expected exactly {"roots": [...]}')
    if not isinstance(data["roots"], list):
        raise _override_failure(path, '"roots" must be a list')
    roots: dict[str, RootEntry] = {}
    for index, item in enumerate(data["roots"]):
        if not isinstance(item, dict) or set(item) != _ROOT_FIELDS:
            raise _override_failure(
                path, f"root {index} must have exactly {', '.join(sorted(_ROOT_FIELDS))}"
            )
        if not isinstance(item["api_origins"], list):
            raise _override_failure(path, f"root {index}: api_origins must be a list")
        try:
            entry = RootEntry(
                kid=item["kid"],
                public_key_b64=item["public_key"],
                environment=item["environment"],
                api_origins=tuple(item["api_origins"]),
            )
        except (TypeError, ValueError) as error:
            raise _override_failure(path, f"root {index}: {error}") from None
        if entry.kid in roots:
            raise _override_failure(path, f"root kid {safe_repr(entry.kid)} is listed twice")
        roots[entry.kid] = entry
    return roots


def load_keyring(override_path: str | os.PathLike | None, allow_override: bool) -> Keyring:
    """
    The production keyring, plus the roots of ``override_path`` when ``allow_override`` is true.

    Callers pass ``allow_override=True`` only in dev mode or under the pytest plugin. An override
    path given without that permission is ignored with a warning. A broken override file raises
    ``KEY_CERTIFICATE_INVALID``; an override root may not reuse a production kid.
    """
    if not override_path:
        return PRODUCTION_KEYRING
    path = os.fspath(override_path)
    if not allow_override:
        logger.warning(
            "lokstep-runtime keyring override %s ignored: overrides are honored only in dev mode "
            "or under the pytest plugin",
            path,
        )
        return PRODUCTION_KEYRING
    try:
        raw = Path(path).read_bytes()
    except OSError as error:
        raise _override_failure(path, f"cannot be read ({error.strerror or error})") from None
    roots = _parse_override(path, raw)
    clashes = sorted(set(roots) & set(PRODUCTION_KEYRING.roots))
    if clashes:
        raise _override_failure(path, f"reuses production root kid(s) {', '.join(clashes)}")
    logger.warning(
        "LOKSTEP RUNTIME KEYRING OVERRIDE IN USE from %s: trusting non-production root(s) %s. "
        "Never use this in production.",
        path,
        ", ".join(f"{entry.kid} ({entry.environment})" for entry in roots.values()),
    )
    return Keyring(roots={**PRODUCTION_KEYRING.roots, **roots})
