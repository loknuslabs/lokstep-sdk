"""Startup validation (design §10): ``validate(config) -> ValidationResult``.

Order, stopping at the first refusal:

1. read ``lokstep.toml`` (``[lokstep] app_id``); decide dev mode (``LOKSTEP_DEV_MODE=1`` and no
   manifest file at all);
2. load the runtime manifest, verify its certificate chain and signature, check its ``app_id``
   against ``lokstep.toml`` and its ``schema_version``;
3. verify the checksum manifest's signature;
4. refuse code-injection paths outside what that manifest protects (ruling R28, ``code_paths``),
   before the tree's result is trusted;
5. verify every protected file (missing, mismatch, unexpected). Integrity always runs when the
   build ships a checksum manifest; with ``policy.integrity.required = false`` only a missing one
   is tolerated (ruling R23), and step 4 then uses the local ``lokstep.toml`` globs;
6. if ``policy.licensing.required``: get the installation ID, validate the license
   (``validate_with_grace``: the stored last-valid answer within ``grace_hours`` while LokSTEP is
   unreachable), store the new answer, start the ``Revalidator``;
7. if ``policy.updates.enabled`` and ``check_on_startup``: check for an update in the background
   and log the result (never blocks, never fails startup);
8. mark the process validated (``is_validated()``).

**Dev mode** (D11, R25) skips steps 2-5 and 7: there is no manifest. It still validates a
**development** license key online, against the built-in production API origin and the production
keyring (never chosen by environment variables), with no offline grace, and logs a loud warning
on every start.

Every outcome is a ``ValidationResult``: refusals are ``ValidationFailure``s with an ``ErrorCode``,
and an unexpected exception becomes ``INTERNAL_ERROR`` (exit 5) with no traceback. The license key
comes from ``LOKSTEP_LICENSE_KEY`` and is masked (last 4 characters) wherever it could appear.
"""

from __future__ import annotations

import json
import logging
import os
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

import httpx

from lokstep_runtime import _state, _testing
from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.installation.store import InstallationStore
from lokstep_runtime.integrity import load_config, verify_integrity
from lokstep_runtime.integrity._glob import GlobError, check_excludes, glob_to_regex_checked
from lokstep_runtime.integrity.config import IntegrityConfig
from lokstep_runtime.licensing.client import (
    LicenseClient,
    LicenseResult,
    utc_now,
    validate_with_grace,
)
from lokstep_runtime.licensing.dev_mode import (
    DEV_MODE_ENV_VAR,
    DEV_MODE_LICENSE_PATH,
    dev_mode_api_origin,
    dev_mode_enabled,
)
from lokstep_runtime.licensing.envelope import mask_license_key
from lokstep_runtime.licensing.revalidator import Revalidator, default_on_failure
from lokstep_runtime.manifest import (
    Keyring,
    load_checksum_manifest,
    load_keyring,
    load_runtime_manifest,
)
from lokstep_runtime.manifest.keyring import KEYRING_ENV_VAR
from lokstep_runtime.manifest.loader import (
    CHECKSUM_MANIFEST_NAME,
    DEFAULT_MANIFEST_DIR,
    SIGNATURE_SUFFIX,
    RuntimeManifest,
)
from lokstep_runtime.startup.code_paths import InterpreterPaths, check_code_paths
from lokstep_runtime.startup.result import ValidationResult
from lokstep_runtime.updates.checker import start_update_check

__all__ = [
    "DEFAULT_CONFIG_PATH",
    "LICENSE_KEY_ENV_VAR",
    "RuntimeConfig",
    "StoreSource",
    "validate",
]

logger = logging.getLogger("lokstep_runtime")

LICENSE_KEY_ENV_VAR = "LOKSTEP_LICENSE_KEY"
DEFAULT_CONFIG_PATH = Path("/app/lokstep.toml")

StoreSource = InstallationStore | Callable[[], InstallationStore]


@dataclass(frozen=True, kw_only=True)
class RuntimeConfig:
    """
    Where to find the build and how to validate it.

    - ``manifest_dir``, ``config_path``: the sealed manifests and ``lokstep.toml``.
    - ``store``: the installation store, or a zero-argument factory for one. A factory is called
      only when licensing runs (after integrity), so it may set up a database first (Task 17's
      Django store runs its migration there).
    - ``license_key``: defaults to ``env["LOKSTEP_LICENSE_KEY"]``. Never shown by ``repr``.
    - ``keyring``: the trusted roots. None means the production keyring, which
      ``LOKSTEP_RUNTIME_KEYRING`` extends only while ``_testing.ALLOW_KEYRING_OVERRIDE`` is set
      in-process (tests). Used in dev mode too.
    - ``env``: the environment to read (defaults to ``os.environ``).
    - ``interpreter``: the paths checked by ruling R28; None means this interpreter's.
    - ``now``: the clock for the offline grace rules (tests).
    - ``on_failure``: what the revalidator calls once when the license stops being valid
      (default ``default_on_failure``: log CRITICAL, then ``SIGTERM`` this process). ``guard()``
      passes its own.
    """

    manifest_dir: Path = DEFAULT_MANIFEST_DIR
    config_path: Path = DEFAULT_CONFIG_PATH
    store: StoreSource
    license_key: str | None = field(default=None, repr=False)
    keyring: Keyring | None = None
    env: Mapping[str, str] = field(default_factory=lambda: os.environ, repr=False)
    interpreter: InterpreterPaths | None = None
    now: Callable[[], datetime] = field(default=utc_now, repr=False)
    on_failure: Callable[[ValidationFailure], None] = field(default=default_on_failure, repr=False)

    def __post_init__(self) -> None:
        if self.license_key is None:
            key = self.env.get(LICENSE_KEY_ENV_VAR)
            object.__setattr__(self, "license_key", key or None)
        object.__setattr__(self, "manifest_dir", Path(self.manifest_dir))
        object.__setattr__(self, "config_path", Path(self.config_path))


class _Run:
    """What one validation has learned so far (kept for the result when a step refuses)."""

    def __init__(self, config: RuntimeConfig, start_revalidator: bool, http: httpx.Client | None):
        self.config = config
        self.start_revalidator = start_revalidator
        self.http = http
        self.dev_mode = False
        self.build: dict | None = None
        self.policy: dict | None = None
        self.license: LicenseResult | None = None
        self.revalidator: Revalidator | None = None
        self.update_check = None

    def result(self, failure: ValidationFailure | None = None) -> ValidationResult:
        return ValidationResult(
            ok=failure is None,
            errors=[] if failure is None else [failure],
            build=self.build,
            policy=self.policy,
            dev_mode=self.dev_mode,
            revalidator=self.revalidator,
            license=self.license,
            update_check=self.update_check,
        )


def _keyring(config: RuntimeConfig) -> Keyring:
    if config.keyring is not None:
        return config.keyring
    return load_keyring(config.env.get(KEYRING_ENV_VAR), _testing.ALLOW_KEYRING_OVERRIDE)


def _store(config: RuntimeConfig) -> InstallationStore:
    source = config.store
    if isinstance(source, InstallationStore):
        return source
    if not callable(source):
        raise ValidationFailure(
            ErrorCode.INSTALLATION_ID_UNAVAILABLE, "no installation store is configured"
        )
    try:
        store = source()
    except ValidationFailure:
        raise
    except Exception as error:
        raise ValidationFailure(
            ErrorCode.INSTALLATION_ID_UNAVAILABLE,
            f"the installation store could not be opened ({type(error).__name__})",
        ) from None
    if not isinstance(store, InstallationStore):
        raise ValidationFailure(
            ErrorCode.INSTALLATION_ID_UNAVAILABLE, "the store factory did not return a store"
        )
    return store


def _checksum_manifest_absent(directory: Path) -> bool:
    """True when neither ``checksums.json`` nor its ``.sig`` exists (a dangling link counts)."""
    for name in (CHECKSUM_MANIFEST_NAME, CHECKSUM_MANIFEST_NAME + SIGNATURE_SUFFIX):
        try:
            os.lstat(directory / name)
        except (FileNotFoundError, NotADirectoryError):
            continue
        except OSError:
            return False  # cannot tell: load it and let the loader refuse
        return False
    return True


def _sections(manifest: RuntimeManifest) -> tuple[dict, dict]:
    document = json.loads(manifest.raw)
    return document["build"], document["policy"]


def _dev_mode_warning(config: RuntimeConfig, origin: str) -> None:
    logger.warning(
        "LOKSTEP DEV MODE: %s=1 and there is no signed manifest in %s. Integrity checks are "
        "SKIPPED and nothing about this build is verified; only a development license key, "
        "validated online at %s, lets it start. Never run a production deployment like this.",
        DEV_MODE_ENV_VAR,
        config.manifest_dir,
        origin,
    )


def _license_dev_mode(run: _Run, integrity: IntegrityConfig, keyring: Keyring) -> None:
    config = run.config
    if not config.license_key:
        raise ValidationFailure(
            ErrorCode.DEV_MODE_LICENSE_REQUIRED,
            f"dev mode needs a development license key (set {LICENSE_KEY_ENV_VAR})",
        )
    store = _store(config)
    client = LicenseClient(
        dev_mode_api_origin(), DEV_MODE_LICENSE_PATH, keyring, integrity.app_id, run.http
    )
    run.license = validate_with_grace(
        client,
        store,
        license_key=config.license_key,
        build_id=None,
        manifest_sha256=None,
        grace_hours=0,
        now=config.now,
    )
    _start_revalidator(run, client, store, grace_hours=0, build_id=None, manifest_sha256=None)


def _license(run: _Run, manifest: RuntimeManifest, keyring: Keyring) -> None:
    config = run.config
    grace_hours = manifest.policy.licensing.grace_hours
    if not config.license_key:
        raise ValidationFailure(
            ErrorCode.LICENSE_REQUIRED,
            f"build {manifest.build.id} requires a license key (set {LICENSE_KEY_ENV_VAR})",
        )
    store = _store(config)
    client = LicenseClient.from_manifest(manifest, keyring, run.http)
    run.license = validate_with_grace(
        client,
        store,
        license_key=config.license_key,
        build_id=manifest.build.id,
        manifest_sha256=manifest.sha256,
        grace_hours=grace_hours,
        now=config.now,
    )
    _start_revalidator(
        run,
        client,
        store,
        grace_hours=grace_hours,
        build_id=manifest.build.id,
        manifest_sha256=manifest.sha256,
    )


def _start_revalidator(
    run: _Run,
    client: LicenseClient,
    store: InstallationStore,
    *,
    grace_hours: int,
    build_id: str | None,
    manifest_sha256: str | None,
) -> None:
    if not run.start_revalidator:
        return
    run.revalidator = Revalidator(
        client,
        store,
        run.license,
        grace_hours,
        run.config.on_failure or default_on_failure,
        license_key=run.config.license_key,
        build_id=build_id,
        manifest_sha256=manifest_sha256,
        now=run.config.now,
    ).start()


def _integrity(run: _Run, integrity: IntegrityConfig, manifest: RuntimeManifest, keyring) -> None:
    """
    Verify the checksum manifest's signature, refuse code paths outside what it protects (R28),
    then verify the tree. Without a checksum manifest (tolerated only when the policy does not
    require one) the code-path checks use the local ``lokstep.toml`` globs.
    """
    config = run.config
    directory = config.manifest_dir
    checksums = None
    if manifest.policy.integrity.required or not _checksum_manifest_absent(directory):
        checksums = load_checksum_manifest(directory, keyring, manifest)
    if checksums is None:
        check_code_paths(integrity, config.env, config.interpreter)
        logger.warning(
            "lokstep-runtime build %s ships no checksum manifest and its policy does not require "
            "one: protected files are not verified",
            manifest.build.id,
        )
        return
    try:
        # The signed globs feed the R28 coverage check before the tree is verified: refuse a bad
        # or unsafe one (R35, a class spanning "/") as an invalid manifest, never as a crash.
        for glob in (*checksums.include, *checksums.exclude):
            glob_to_regex_checked(glob)
        check_excludes(checksums.exclude)
    except GlobError as error:
        raise ValidationFailure(ErrorCode.CHECKSUM_MANIFEST_INVALID, str(error)) from None
    check_code_paths(
        integrity,
        config.env,
        config.interpreter,
        include=list(checksums.include),
        exclude=list(checksums.exclude),
    )
    verify_integrity(integrity, manifest, checksums)


def _validate(run: _Run) -> None:
    config = run.config
    run.dev_mode = dev_mode_enabled(config.env, config.manifest_dir)
    integrity = load_config(config.config_path)
    keyring = _keyring(config)

    if run.dev_mode:
        _dev_mode_warning(config, dev_mode_api_origin())
        _license_dev_mode(run, integrity, keyring)
        return

    manifest = load_runtime_manifest(config.manifest_dir, keyring, integrity.app_id)
    run.build, run.policy = _sections(manifest)
    _integrity(run, integrity, manifest, keyring)
    if manifest.policy.licensing.required:
        _license(run, manifest, keyring)
    updates = manifest.policy.updates
    if updates.enabled and updates.check_on_startup:
        _start_update_check(run, manifest)


def _start_update_check(run: _Run, manifest: RuntimeManifest) -> None:
    """Start the background update check. Nothing here can fail or block startup."""
    try:
        run.update_check = start_update_check(
            manifest.api.origin, manifest.api.version_check_path, manifest.build.id, run.http
        )
    except Exception as error:
        logger.warning(
            "lokstep-runtime %s: the update check could not start (%s); startup is not affected",
            ErrorCode.UPDATE_API_UNAVAILABLE.value,
            type(error).__name__,
        )


def _scrub(failure: ValidationFailure, license_key: str | None) -> ValidationFailure:
    if license_key and license_key in failure.detail:
        return ValidationFailure(
            failure.code, failure.detail.replace(license_key, mask_license_key(license_key))
        )
    return failure


def validate(
    config: RuntimeConfig,
    *,
    start_revalidator: bool = True,
    http: httpx.Client | None = None,
) -> ValidationResult:
    """
    Validate this process's build (order in the module docstring) and return the result; never
    raises. ``start_revalidator=False`` validates once (the ``validate`` CLI). ``http`` replaces
    the HTTP client for license validation and the update check (tests use
    ``httpx.MockTransport``).

    Inside a pytest process that loaded ``lokstep_runtime.pytest_plugin`` this returns an ok
    result at once, with no I/O.
    """
    if _testing.validation_disabled():
        _state.set_validated(True)
        return ValidationResult(
            ok=True, errors=[], build=None, policy=None, dev_mode=False, revalidator=None
        )

    run = _Run(config, start_revalidator, http)
    license_key = getattr(config, "license_key", None)
    try:
        _validate(run)
    except ValidationFailure as refusal:
        failure = _scrub(refusal, license_key)
    except Exception as error:
        failure = _scrub(
            ValidationFailure(
                ErrorCode.INTERNAL_ERROR,
                f"validation failed unexpectedly ({type(error).__name__}: {error})",
            ),
            license_key,
        )
    else:
        _state.set_validated(True)
        logger.info(
            "lokstep-runtime validated %s",
            "dev mode (no build)" if run.dev_mode else f"build {run.build['id']}",
        )
        return run.result()

    _state.set_validated(False)
    if run.revalidator is not None:  # pragma: no cover - started only as the last step
        run.revalidator.stop()
        run.revalidator = None
    logger.error("lokstep-runtime refused to start: %s: %s", failure.code.value, failure.detail)
    return run.result(failure)
