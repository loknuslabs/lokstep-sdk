"""Dev mode (design D11, ruling R25): no manifest and ``LOKSTEP_DEV_MODE=1``.

Dev mode skips integrity (there is no signed manifest to check against) but still requires an
online-validated **development** license key (LokSTEP answers ``DEV_MODE_LICENSE_REQUIRED``
otherwise). With no manifest to name an API or a keyring, both are built in: the license is
validated against ``PRODUCTION_API_ORIGIN`` and the production keyring. Environment variables never
choose either. Tests redirect them only in-process: ``_testing.override_dev_mode_api_origin`` for
the origin, and ``_testing.allow_keyring_override`` to let ``LOKSTEP_RUNTIME_KEYRING`` extend the
production roots.

PRODUCTION_API_ORIGIN
---------------------
A placeholder until the LokSTEP operators confirm the production API origin (the origin of the
production ``ENFORCEMENT_RUNTIME_API_BASE_URL``). Like the empty production keyring, it fails
closed: until the production root is pinned, every dev-mode answer is refused. When the origin is
confirmed, set it here, make sure the production root in ``manifest/keyring.py`` lists it in
``api_origins``, and release a new ``runtime-v`` version.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

import httpx

from lokstep_runtime import _testing
from lokstep_runtime.licensing.client import REQUEST_TIMEOUT_SECONDS, LicenseClient
from lokstep_runtime.manifest.keyring import KEYRING_ENV_VAR, Keyring, load_keyring
from lokstep_runtime.manifest.loader import (
    CHECKSUM_MANIFEST_NAME,
    DEFAULT_MANIFEST_DIR,
    RUNTIME_MANIFEST_NAME,
    SIGNATURE_SUFFIX,
)

__all__ = [
    "DEV_MODE_ENV_VAR",
    "DEV_MODE_LICENSE_PATH",
    "PRODUCTION_API_ORIGIN",
    "dev_mode_api_origin",
    "dev_mode_client",
    "dev_mode_enabled",
    "dev_mode_keyring",
]

DEV_MODE_ENV_VAR = "LOKSTEP_DEV_MODE"
# PLACEHOLDER, to be confirmed by the LokSTEP operators (see the module docstring).
PRODUCTION_API_ORIGIN = "https://lokstep-api.loknuslabs.io"
DEV_MODE_LICENSE_PATH = "/api/v1/runtime/license/validate/"

_MANIFEST_FILES = (
    RUNTIME_MANIFEST_NAME,
    RUNTIME_MANIFEST_NAME + SIGNATURE_SUFFIX,
    CHECKSUM_MANIFEST_NAME,
    CHECKSUM_MANIFEST_NAME + SIGNATURE_SUFFIX,
)


def _manifest_present(directory: Path) -> bool:
    """True when any manifest file exists (a dangling symlink counts) or presence is unknowable."""
    for name in _MANIFEST_FILES:
        try:
            os.lstat(directory / name)
        except (FileNotFoundError, NotADirectoryError):
            continue
        except OSError:
            return True  # cannot tell: fail closed, out of dev mode
        return True
    return False


def dev_mode_enabled(
    env: Mapping[str, str], manifest_dir: str | os.PathLike = DEFAULT_MANIFEST_DIR
) -> bool:
    """
    ``LOKSTEP_DEV_MODE`` is exactly ``"1"`` and ``manifest_dir`` holds none of the four manifest
    files. A built image always has its manifests, so setting the variable there changes nothing:
    the manifests are verified as usual.
    """
    if env.get(DEV_MODE_ENV_VAR) != "1":
        return False
    return not _manifest_present(Path(manifest_dir))


def dev_mode_api_origin() -> str:
    """``PRODUCTION_API_ORIGIN``, unless a test overrides it in-process."""
    return _testing.DEV_MODE_API_ORIGIN or PRODUCTION_API_ORIGIN


def dev_mode_keyring(env: Mapping[str, str] | None = None) -> Keyring:
    """
    The production keyring. ``LOKSTEP_RUNTIME_KEYRING`` (read from ``env``) extends it only while
    ``_testing.ALLOW_KEYRING_OVERRIDE`` is set in-process.
    """
    env = os.environ if env is None else env
    return load_keyring(env.get(KEYRING_ENV_VAR), _testing.ALLOW_KEYRING_OVERRIDE)


def dev_mode_client(
    app_id: str,
    *,
    env: Mapping[str, str] | None = None,
    http: httpx.Client | None = None,
    timeout: float = REQUEST_TIMEOUT_SECONDS,
) -> LicenseClient:
    """
    The license client for dev mode: ``dev_mode_api_origin() + DEV_MODE_LICENSE_PATH``, verified
    with ``dev_mode_keyring(env)``. ``app_id`` is ``lokstep.toml``'s ``[lokstep] app_id``.
    """
    return LicenseClient(
        dev_mode_api_origin(),
        DEV_MODE_LICENSE_PATH,
        dev_mode_keyring(env),
        app_id,
        http,
        timeout=timeout,
    )
