"""Load and verify the signed build manifests in ``/app/lokstep/`` (design §8.1, §8.2).

CI writes ``runtime-manifest.json`` (schema 1) and ``checksums.json`` (schema 2) as exactly their
canonical bytes (no trailing newline), next to their ``.sig`` envelopes. Both files must equal
``canonicalize`` of their parse, so a file that verifies but would be read differently (duplicate
keys, floats, other layout) is refused.

- ``runtime-manifest.json.sig`` signs the runtime manifest's exact bytes.
- ``checksums.json.sig`` signs ``canonicalize`` of the *checksum digest statement*: the build ID,
  the SHA-256 of the exact ``checksums.json`` bytes and the SHA-256 of the runtime manifest's
  bytes. CI builds ``checksums.json`` and LokSTEP only ever sees its digest, so the loader rebuilds
  the statement from the files it read and verifies the envelope over that.

Certificate validity is judged at the runtime manifest's ``issued_at``, which also anchors the
checksum manifest (both are signed by the build's one app key).
"""

from __future__ import annotations

import hashlib
import os
import posixpath
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from types import MappingProxyType
from typing import Any, Mapping
from urllib.parse import urlsplit

from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.manifest._encoding import parse_timestamp, safe_repr
from lokstep_runtime.manifest.canonical import canonicalize, parse_strict_json
from lokstep_runtime.manifest.keyring import Keyring, RootEntry, origin_of
from lokstep_runtime.manifest.signatures import verify_envelope

__all__ = [
    "CHECKSUM_MANIFEST_NAME",
    "CHECKSUM_MANIFEST_SCHEMA_VERSION",
    "DEFAULT_MANIFEST_DIR",
    "DIGEST_STATEMENT_TYPE",
    "HASH_ALGORITHM",
    "RUNTIME_MANIFEST_NAME",
    "RUNTIME_MANIFEST_SCHEMA_VERSION",
    "SCHEMA_VERSION",
    "SIGNATURE_SUFFIX",
    "ApiConfig",
    "BuildInfo",
    "BuildSource",
    "ChecksumManifest",
    "IntegrityPolicy",
    "LicensingPolicy",
    "Policy",
    "RuntimeManifest",
    "UpdatesPolicy",
    "checksum_digest_statement",
    "load_checksum_manifest",
    "load_runtime_manifest",
]

RUNTIME_MANIFEST_SCHEMA_VERSION = 1
# checksums.json and the digest statement its signature covers. Schema 1 was signed over the file.
CHECKSUM_MANIFEST_SCHEMA_VERSION = 2
# Kept for callers of 0.1: the runtime manifest's schema.
SCHEMA_VERSION = RUNTIME_MANIFEST_SCHEMA_VERSION
DIGEST_STATEMENT_TYPE = "checksum_manifest_digest"
HASH_ALGORITHM = "sha256"
DEFAULT_MANIFEST_DIR = Path("/app/lokstep")
RUNTIME_MANIFEST_NAME = "runtime-manifest.json"
CHECKSUM_MANIFEST_NAME = "checksums.json"
SIGNATURE_SUFFIX = ".sig"

_HEX_DIGEST = re.compile(r"[0-9a-f]{64}")


# --- typed views ---------------------------------------------------------------------------


@dataclass(frozen=True)
class BuildSource:
    repository: str
    sha: str
    auth: str


@dataclass(frozen=True)
class BuildInfo:
    id: str
    app_id: str
    app_slug: str
    version: str
    channel: str
    distribution: str
    platform: str
    architecture: str
    component: str
    source: BuildSource


@dataclass(frozen=True)
class LicensingPolicy:
    required: bool
    grace_hours: int


@dataclass(frozen=True)
class IntegrityPolicy:
    required: bool
    algorithm: str
    manifest: str


@dataclass(frozen=True)
class UpdatesPolicy:
    enabled: bool
    check_on_startup: bool


@dataclass(frozen=True)
class Policy:
    node_revisions: tuple[tuple[str, int], ...]
    licensing: LicensingPolicy
    integrity: IntegrityPolicy
    updates: UpdatesPolicy


@dataclass(frozen=True)
class ApiConfig:
    """
    ``base_url`` is the signed value as written. ``origin`` is its verified, normalized origin
    (``scheme://host[:port]``, bound to the signing root); build request URLs from ``origin`` and
    the fixed paths, as ``license_validation_url`` and ``version_check_url`` do.
    """

    base_url: str
    license_validation_path: str
    version_check_path: str
    origin: str

    @property
    def license_validation_url(self) -> str:
        return self.origin + self.license_validation_path

    @property
    def version_check_url(self) -> str:
        return self.origin + self.version_check_path


@dataclass(frozen=True)
class RuntimeManifest:
    """
    A verified runtime manifest (§8.1). ``raw`` is the exact file bytes and ``sha256`` their hex
    digest (the ``runtime_manifest_sha256`` license validation sends). ``kid``/``certificate`` are
    the app key that signed it and ``root`` the pinned root that certified that key.
    """

    schema_version: int
    issued_at: datetime
    build: BuildInfo
    policy: Policy
    api: ApiConfig
    raw: bytes
    sha256: str
    kid: str
    certificate: dict
    root: RootEntry


@dataclass(frozen=True)
class ChecksumManifest:
    """
    A verified checksum manifest (§8.2). ``files`` maps a path relative to ``root`` to its
    lowercase hex SHA-256, or ``link:<target>`` for a symlink.
    """

    schema_version: int
    build_id: str
    algorithm: str
    root: str
    include: tuple[str, ...]
    exclude: tuple[str, ...]
    files: Mapping[str, str]
    raw: bytes
    sha256: str
    kid: str


# --- reading -------------------------------------------------------------------------------


class _Shape(Exception):
    """A field has the wrong shape; converted to the caller's error code."""


def _read(path: Path, code: ErrorCode) -> bytes:
    try:
        return path.read_bytes()
    except FileNotFoundError:
        raise ValidationFailure(code, f"{path} is missing") from None
    except IsADirectoryError:
        raise ValidationFailure(code, f"{path} is a directory, not a file") from None
    except OSError as error:
        raise ValidationFailure(
            code, f"{path} cannot be read ({error.strerror or error})"
        ) from None


def _parse_canonical(raw: bytes, path: Path, code: ErrorCode) -> dict:
    """Parse strictly and require ``raw`` to be exactly the canonical form of what it parses to."""
    try:
        document = parse_strict_json(raw)
        canonical = canonicalize(document)
    except (TypeError, ValueError, RecursionError) as error:
        raise ValidationFailure(code, f"{path} is not valid canonical JSON: {error}") from None
    if canonical != raw:
        raise ValidationFailure(
            code, f"{path} is not in canonical form (re-serializing changes its bytes)"
        )
    if not isinstance(document, dict):
        raise ValidationFailure(code, f"{path} is not a JSON object")
    return document


def _parse_envelope(raw: bytes, path: Path, code: ErrorCode) -> dict:
    try:
        envelope = parse_strict_json(raw)
    except ValueError as error:
        raise ValidationFailure(code, f"{path} is not valid JSON: {error}") from None
    if not isinstance(envelope, dict):
        raise ValidationFailure(code, f"{path} is not a JSON object")
    return envelope


def _require_schema(document: dict, path: Path, expected: int) -> None:
    version = document.get("schema_version")
    if type(version) is not int or version != expected:
        raise ValidationFailure(
            ErrorCode.UNSUPPORTED_MANIFEST_VERSION,
            f"{path} has schema_version {safe_repr(version)}; this runtime supports {expected}",
        )


# --- field access --------------------------------------------------------------------------


def _obj(parent: dict, key: str, where: str) -> dict:
    value = parent.get(key)
    if not isinstance(value, dict):
        raise _Shape(f"{where}{key} must be an object")
    return value


def _str(parent: dict, key: str, where: str, *, allow_empty: bool = True) -> str:
    value = parent.get(key)
    if not isinstance(value, str) or (not allow_empty and not value):
        raise _Shape(f"{where}{key} must be a {'' if allow_empty else 'non-empty '}string")
    return value


def _bool(parent: dict, key: str, where: str) -> bool:
    value = parent.get(key)
    if type(value) is not bool:
        raise _Shape(f"{where}{key} must be true or false")
    return value


def _int(parent: dict, key: str, where: str, *, minimum: int = 0) -> int:
    value = parent.get(key)
    if type(value) is not int or value < minimum:
        raise _Shape(f"{where}{key} must be an integer >= {minimum}")
    return value


def _path(parent: dict, key: str, where: str) -> str:
    value = _str(parent, key, where)
    if not value.startswith("/"):
        raise _Shape(f"{where}{key} must be an absolute path")
    return value


def _api_path(parent: dict, key: str, where: str) -> str:
    """An absolute URL path that, appended to an origin, cannot change host, query or fragment."""
    value = _path(parent, key, where)
    if (
        value.startswith("//")
        or any(ch in value for ch in "?#\\")
        or any(ch.isspace() or ord(ch) < 0x20 or ord(ch) == 0x7F for ch in value)
    ):
        raise _Shape(f"{where}{key} must be a plain absolute path, not {safe_repr(value)}")
    return value


def _api_origin(base_url: str) -> str:
    """The origin of ``base_url``, which may carry no path but ``/``, no query, fragment or user."""
    try:
        origin = origin_of(base_url)
    except ValueError as error:
        raise _Shape(f"api.base_url {safe_repr(base_url)}: {error}") from None
    if urlsplit(base_url).path not in ("", "/") or "\\" in base_url:
        raise _Shape(f"api.base_url {safe_repr(base_url)} must be an origin with no path")
    return origin


def _str_list(parent: dict, key: str, where: str) -> tuple[str, ...]:
    value = parent.get(key)
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise _Shape(f"{where}{key} must be a list of strings")
    return tuple(value)


def _node_revisions(policy: dict) -> tuple[tuple[str, int], ...]:
    value = policy.get("node_revisions")
    if not isinstance(value, list):
        raise _Shape("policy.node_revisions must be a list")
    pairs = []
    for item in value:
        if (
            not isinstance(item, list)
            or len(item) != 2
            or not isinstance(item[0], str)
            or type(item[1]) is not int
        ):
            raise _Shape("policy.node_revisions entries must be [node id, revision]")
        pairs.append((item[0], item[1]))
    return tuple(pairs)


def _runtime_shape(document: dict) -> tuple[BuildInfo, Policy, ApiConfig]:
    build = _obj(document, "build", "")
    source = _obj(build, "source", "build.")
    policy = _obj(document, "policy", "")
    licensing = _obj(policy, "licensing", "policy.")
    integrity = _obj(policy, "integrity", "policy.")
    updates = _obj(policy, "updates", "policy.")
    api = _obj(document, "api", "")
    return (
        BuildInfo(
            id=_str(build, "id", "build.", allow_empty=False),
            app_id=_str(build, "app_id", "build.", allow_empty=False),
            app_slug=_str(build, "app_slug", "build."),
            version=_str(build, "version", "build."),
            channel=_str(build, "channel", "build."),
            distribution=_str(build, "distribution", "build."),
            platform=_str(build, "platform", "build."),
            architecture=_str(build, "architecture", "build."),
            component=_str(build, "component", "build."),
            source=BuildSource(
                repository=_str(source, "repository", "build.source."),
                sha=_str(source, "sha", "build.source."),
                auth=_str(source, "auth", "build.source."),
            ),
        ),
        Policy(
            node_revisions=_node_revisions(policy),
            licensing=LicensingPolicy(
                required=_bool(licensing, "required", "policy.licensing."),
                grace_hours=_int(licensing, "grace_hours", "policy.licensing."),
            ),
            integrity=IntegrityPolicy(
                required=_bool(integrity, "required", "policy.integrity."),
                algorithm=_str(integrity, "algorithm", "policy.integrity."),
                manifest=_str(integrity, "manifest", "policy.integrity."),
            ),
            updates=UpdatesPolicy(
                enabled=_bool(updates, "enabled", "policy.updates."),
                check_on_startup=_bool(updates, "check_on_startup", "policy.updates."),
            ),
        ),
        ApiConfig(
            base_url=_str(api, "base_url", "api."),
            license_validation_path=_api_path(api, "license_validation_path", "api."),
            version_check_path=_api_path(api, "version_check_path", "api."),
            origin=_api_origin(_str(api, "base_url", "api.")),
        ),
    )


# --- runtime manifest ----------------------------------------------------------------------


def load_runtime_manifest(
    dir: str | os.PathLike, keyring: Keyring, expected_app_id: str
) -> RuntimeManifest:
    """
    Load ``runtime-manifest.json`` from ``dir`` and verify it.

    Order: both files exist (``MANIFEST_NOT_FOUND``); the bytes are strict canonical JSON
    (``MANIFEST_SIGNATURE_INVALID``); ``schema_version`` is 1 (``UNSUPPORTED_MANIFEST_VERSION``);
    every §8.1 field has its type (``MANIFEST_SIGNATURE_INVALID``); the envelope verifies at
    ``issued_at`` with a certificate for the manifest's ``build.app_id``
    (``KEY_CERTIFICATE_INVALID`` / ``MANIFEST_SIGNATURE_INVALID``); ``api.base_url``'s origin is
    one the root is bound to (``MANIFEST_SIGNATURE_INVALID``); and ``build.app_id`` equals
    ``expected_app_id`` from ``lokstep.toml`` (``BUILD_IDENTITY_INVALID``).
    """
    directory = Path(dir)
    manifest_path = directory / RUNTIME_MANIFEST_NAME
    sig_path = directory / (RUNTIME_MANIFEST_NAME + SIGNATURE_SUFFIX)
    invalid = ErrorCode.MANIFEST_SIGNATURE_INVALID

    raw = _read(manifest_path, ErrorCode.MANIFEST_NOT_FOUND)
    sig_raw = _read(sig_path, ErrorCode.MANIFEST_NOT_FOUND)
    document = _parse_canonical(raw, manifest_path, invalid)
    _require_schema(document, manifest_path, RUNTIME_MANIFEST_SCHEMA_VERSION)
    try:
        issued_at = parse_timestamp(document.get("issued_at"))
    except ValueError as error:
        raise ValidationFailure(invalid, f"{manifest_path} issued_at: {error}") from None
    try:
        build, policy, api = _runtime_shape(document)
    except _Shape as error:
        raise ValidationFailure(invalid, f"{manifest_path}: {error}") from None

    envelope = _parse_envelope(sig_raw, sig_path, invalid)
    root = verify_envelope(
        raw, envelope, keyring, issued_at=issued_at, expected_app_id=build.app_id
    )

    if api.origin not in root.api_origins:
        raise ValidationFailure(
            invalid,
            f"{manifest_path} api.base_url origin {safe_repr(api.origin)} is not bound to root "
            f"{safe_repr(root.kid)} ({root.environment}: {', '.join(root.api_origins)})",
        )
    if build.app_id != expected_app_id:
        raise ValidationFailure(
            ErrorCode.BUILD_IDENTITY_INVALID,
            f"{manifest_path} is for app {safe_repr(build.app_id)}, but lokstep.toml says "
            f"{safe_repr(expected_app_id)}",
        )
    return RuntimeManifest(
        schema_version=RUNTIME_MANIFEST_SCHEMA_VERSION,
        issued_at=issued_at,
        build=build,
        policy=policy,
        api=api,
        raw=raw,
        sha256=hashlib.sha256(raw).hexdigest(),
        kid=envelope["kid"],
        certificate=envelope["certificate"],
        root=root,
    )


# --- checksum manifest ---------------------------------------------------------------------


def _relative_path(path: Any) -> bool:
    if not isinstance(path, str) or not path or "\\" in path or "\x00" in path:
        return False
    if path.startswith("/") or posixpath.normpath(path) != path:
        return False
    return ".." not in path.split("/")


def _file_entry(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    if value.startswith("link:"):
        return len(value) > len("link:")
    return _HEX_DIGEST.fullmatch(value) is not None


def _checksum_files(document: dict) -> Mapping[str, str]:
    files = document.get("files")
    if not isinstance(files, dict):
        raise _Shape("files must be an object")
    for path, value in files.items():
        if not _relative_path(path):
            raise _Shape(f"files has an invalid relative path {safe_repr(path)}")
        if not _file_entry(value):
            raise _Shape(
                f"files[{safe_repr(path)}] must be a lowercase sha256 hex digest or link:<target>"
            )
    return MappingProxyType(dict(files))


def checksum_digest_statement(
    *, build_id: str, checksum_manifest_sha256: str, runtime_manifest_sha256: str
) -> dict:
    """
    The statement LokSTEP signs at finalize, for ``checksums.json`` bytes with SHA-256
    ``checksum_manifest_sha256`` under the runtime manifest with SHA-256
    ``runtime_manifest_sha256``. ``checksums.json.sig`` signs ``canonicalize`` of it. CI builds it
    to check the answer; the loader rebuilds it from the files in the image.
    """
    return {
        "schema_version": CHECKSUM_MANIFEST_SCHEMA_VERSION,
        "type": DIGEST_STATEMENT_TYPE,
        "build_id": build_id,
        "algorithm": HASH_ALGORITHM,
        "checksum_manifest_sha256": checksum_manifest_sha256,
        "runtime_manifest_sha256": runtime_manifest_sha256,
    }


def load_checksum_manifest(
    dir: str | os.PathLike, keyring: Keyring, runtime_manifest: RuntimeManifest
) -> ChecksumManifest:
    """
    Load ``checksums.json`` from ``dir`` and verify it against an already verified runtime manifest.

    Missing or malformed files, a non-canonical file, the wrong build ID or algorithm raise
    ``CHECKSUM_MANIFEST_INVALID``; ``schema_version != 2`` raises ``UNSUPPORTED_MANIFEST_VERSION``.
    The envelope must be made by the runtime manifest's app key and verify, at the runtime
    manifest's ``issued_at``, over ``canonicalize(checksum_digest_statement(...))`` built from this
    file's SHA-256 and the runtime manifest's; otherwise ``CHECKSUM_SIGNATURE_INVALID``.
    """
    directory = Path(dir)
    manifest_path = directory / CHECKSUM_MANIFEST_NAME
    sig_path = directory / (CHECKSUM_MANIFEST_NAME + SIGNATURE_SUFFIX)
    invalid = ErrorCode.CHECKSUM_MANIFEST_INVALID
    bad_signature = ErrorCode.CHECKSUM_SIGNATURE_INVALID

    raw = _read(manifest_path, invalid)
    sig_raw = _read(sig_path, invalid)
    document = _parse_canonical(raw, manifest_path, invalid)
    _require_schema(document, manifest_path, CHECKSUM_MANIFEST_SCHEMA_VERSION)
    try:
        build_id = _str(document, "build_id", "", allow_empty=False)
        algorithm = _str(document, "algorithm", "")
        root = _path(document, "root", "")
        include = _str_list(document, "include", "")
        exclude = _str_list(document, "exclude", "")
        files = _checksum_files(document)
    except _Shape as error:
        raise ValidationFailure(invalid, f"{manifest_path}: {error}") from None
    if algorithm != HASH_ALGORITHM:
        raise ValidationFailure(
            invalid, f"{manifest_path} algorithm {safe_repr(algorithm)} is not {HASH_ALGORITHM}"
        )
    if build_id != runtime_manifest.build.id:
        raise ValidationFailure(
            invalid,
            f"{manifest_path} is for build {safe_repr(build_id)}, "
            f"not {safe_repr(runtime_manifest.build.id)}",
        )

    envelope = _parse_envelope(sig_raw, sig_path, bad_signature)
    if (
        envelope.get("kid") != runtime_manifest.kid
        or envelope.get("certificate") != runtime_manifest.certificate
    ):
        raise ValidationFailure(
            bad_signature,
            f"{sig_path} is not signed by the runtime manifest's key "
            f"{safe_repr(runtime_manifest.kid)}",
        )
    sha256 = hashlib.sha256(raw).hexdigest()
    statement = checksum_digest_statement(
        build_id=build_id,
        checksum_manifest_sha256=sha256,
        runtime_manifest_sha256=hashlib.sha256(runtime_manifest.raw).hexdigest(),
    )
    verify_envelope(
        canonicalize(statement),
        envelope,
        keyring,
        issued_at=runtime_manifest.issued_at,
        expected_app_id=runtime_manifest.build.app_id,
        signature_error=bad_signature,
    )
    return ChecksumManifest(
        schema_version=CHECKSUM_MANIFEST_SCHEMA_VERSION,
        build_id=build_id,
        algorithm=algorithm,
        root=root,
        include=include,
        exclude=exclude,
        files=files,
        raw=raw,
        sha256=sha256,
        kid=runtime_manifest.kid,
    )
