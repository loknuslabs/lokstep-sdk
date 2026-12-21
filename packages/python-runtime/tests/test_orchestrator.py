"""Startup orchestration (Task 16): the design §10 order, scenarios B, C and E, dev mode, the
integrity rules of ruling R23, the code-path rules of R28 and the ``validate`` CLI."""

from __future__ import annotations

import json
import logging
import os
import sys
from dataclasses import dataclass, replace
from datetime import datetime, timedelta
from pathlib import Path

import httpx
import pytest
from helpers import (
    DEFAULT_APP_ID,
    DEFAULT_BASE_URL,
    DEFAULT_BUILD_ID,
    DEFAULT_ISSUED_AT,
    AppKey,
    Root,
    checksum_manifest,
    runtime_manifest,
    timestamp,
    write_manifests,
)

from lokstep_runtime import ErrorCode, ValidationFailure, _state, _testing, cli
from lokstep_runtime.installation import FileInstallationStore, InstallationStore
from lokstep_runtime.integrity import build_checksum_document, load_config
from lokstep_runtime.licensing.revalidator import Revalidator
from lokstep_runtime.manifest.canonical import canonicalize
from lokstep_runtime.startup import (
    CODE_PATH_ENV_VARS,
    LICENSE_KEY_ENV_VAR,
    REFUSED_PYTHON_ENV_VARS,
    InterpreterPaths,
    RuntimeConfig,
    ValidationResult,
    check_code_paths,
    exit_code_for,
    is_validated,
    refused_environment,
    validate,
)

LICENSE_PATH = "/api/v1/runtime/license/validate/"
VERSION_PATH = "/api/v1/runtime/versions/check/"
KEY = "6f0c3c2e-1b7a-4f0e-9d1e-2b8f6a1caf3e"
ISSUED = DEFAULT_ISSUED_AT
NEWER_BUILD_ID = "99999999-8888-4777-8666-555555555555"


class Clock:
    def __init__(self, moment: datetime):
        self.moment = moment

    def __call__(self) -> datetime:
        return self.moment


def signed(app_key: AppKey, payload: dict) -> dict:
    canonical = canonicalize(payload)
    return {"payload": json.loads(canonical), **app_key.envelope(canonical)}


class LokSTEP:
    """A stand-in LokSTEP API that records every request. Swap ``license``/``versions``."""

    def __init__(self, app_key: AppKey):
        self.app_key = app_key
        self.requests: list[httpx.Request] = []
        self.license = self.license_ok
        self.versions = self.versions_newer

    def handler(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        body = json.loads(request.content) if request.content else None
        if request.url.path == LICENSE_PATH:
            return self.license(body, request)
        if request.url.path == VERSION_PATH:
            return self.versions(body, request)
        return httpx.Response(404, text="<html>not found</html>")

    def paths(self) -> list[str]:
        return [request.url.path for request in self.requests]

    def license_ok(self, body: dict, request: httpx.Request) -> httpx.Response:
        payload = {
            "valid": True,
            "app_id": DEFAULT_APP_ID,
            "build_id": body["build_id"],
            "installation_id": body["installation_id"],
            "nonce": body["nonce"],
            "issued_at": timestamp(ISSUED),
            "revalidate_after": timestamp(ISSUED + timedelta(hours=24)),
            "license_expires_at": None,
        }
        return httpx.Response(200, json=signed(self.app_key, payload))

    def license_refused(self, code: str, status: int = 403):
        def answer(body: dict, request: httpx.Request) -> httpx.Response:
            payload = {
                "valid": False,
                "error": code,
                "app_id": DEFAULT_APP_ID,
                "build_id": body["build_id"],
                "installation_id": body["installation_id"],
                "nonce": body["nonce"],
                "issued_at": timestamp(ISSUED),
            }
            return httpx.Response(status, json=signed(self.app_key, payload))

        return answer

    def versions_newer(self, body: dict, request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "update_available": True,
                "latest": {
                    "build_id": NEWER_BUILD_ID,
                    "version": "1.3.0",
                    "release_link": "https://example.test/releases/1.3.0",
                    "released_at": "2026-12-22T09:00:00Z",
                },
            },
        )

    @staticmethod
    def down(body, request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("connection refused", request=request)


@dataclass
class Image:
    """A sealed image: a protected tree, ``lokstep.toml`` and the four signed manifest files."""

    tmp: Path
    root: Path
    purelib: Path
    stdlib: Path
    config_path: Path
    manifest_dir: Path
    lokstep_root: Root
    app_key: AppKey | None = None

    def seal(self, *, write_checksums: bool = True, **runtime_options) -> Image:
        config = load_config(self.config_path)
        document = {
            **checksum_manifest(),
            **build_checksum_document(config),
            "root": str(self.root),
        }
        written = write_manifests(
            self.manifest_dir,
            root=self.lokstep_root,
            runtime=runtime_manifest(**runtime_options),
            checksums=document,
            write_checksums=write_checksums,
        )
        self.app_key = written.app_key
        return self

    def clean_interpreter(self, **changes) -> InterpreterPaths:
        values = dict(
            user_site_enabled=False,
            user_site=None,
            site_packages=(str(self.purelib),),
            sys_path=(
                str(self.root),
                str(self.stdlib),
                str(self.stdlib / "lib-dynload"),
                str(self.purelib),
            ),
            stdlib=(str(self.stdlib), str(self.stdlib / "lib-dynload")),
            zip_paths=(str(self.tmp / "python311.zip"),),
            pycache_prefix=None,
            platlibdir="lib",
            isolated=True,
            dont_write_bytecode=True,
        )
        values.update(changes)
        return InterpreterPaths(**values)

    def config(self, **changes) -> RuntimeConfig:
        values = dict(
            manifest_dir=self.manifest_dir,
            config_path=self.config_path,
            store=FileInstallationStore(self.tmp / "state"),
            license_key=KEY,
            keyring=self.lokstep_root.keyring(),
            env={},
            interpreter=self.clean_interpreter(),
            now=Clock(ISSUED + timedelta(minutes=1)),
        )
        values.update(changes)
        return RuntimeConfig(**values)


@pytest.fixture(autouse=True)
def fresh_process(monkeypatch):
    monkeypatch.setattr(_state, "_validated", False)
    monkeypatch.setattr(_testing, "VALIDATION_DISABLED_FOR_TESTS", False)


@pytest.fixture
def image(tmp_path: Path, monkeypatch) -> Image:
    root = tmp_path / "app"
    (root / "core").mkdir(parents=True)
    (root / "core/views.py").write_text("print('views')\n")
    (root / "main.py").write_text("print('hi')\n")
    (root / "media").mkdir()
    (root / "runtime").mkdir()
    purelib = tmp_path / "site-packages"
    (purelib / "lokstep_runtime").mkdir(parents=True)
    (purelib / "lokstep_runtime/__init__.py").write_text("runtime")
    stdlib = tmp_path / "stdlib"
    (stdlib / "lib-dynload").mkdir(parents=True)
    config_path = tmp_path / "lokstep.toml"
    config_path.write_text(
        f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\nroot = "{root}"\n'
        '[integrity]\ninclude = ["**/*"]\nexclude = ["media/**", "runtime/**"]\n'
        "protect_site_packages = true\n"
    )
    monkeypatch.setattr(
        "lokstep_runtime.integrity.config.resolve_site_dirs",
        lambda _config: {"@site-packages/": purelib},
    )
    return Image(tmp_path, root, purelib, stdlib, config_path, root / "lokstep", Root())


def http_for(api: LokSTEP) -> httpx.Client:
    return httpx.Client(transport=httpx.MockTransport(api.handler))


def failing_http() -> tuple[httpx.Client, list[httpx.Request]]:
    """Networking is unavailable: every request fails, and is recorded."""
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        if request.url.path == LICENSE_PATH:
            raise AssertionError("the license API must not be called")
        raise httpx.ConnectError("network is unreachable", request=request)

    return httpx.Client(transport=httpx.MockTransport(handler)), seen


class ExplodingStore:
    """An installation store that must never be touched."""

    def get_or_create_installation_id(self) -> str:
        raise AssertionError("store used")

    def load_last_envelope(self):
        raise AssertionError("store used")

    def save_envelope(self, env) -> None:
        raise AssertionError("store used")

    def clear_envelope(self) -> None:
        raise AssertionError("store used")


def only_error(result: ValidationResult) -> ValidationFailure:
    assert result.ok is False
    assert len(result.errors) == 1
    return result.errors[0]


# --- the happy path ----------------------------------------------------------------------------


def test_full_validation_is_ok(image: Image, caplog):
    caplog.set_level(logging.INFO, logger="lokstep_runtime")
    image.seal()
    api = LokSTEP(image.app_key)
    result = validate(image.config(), start_revalidator=False, http=http_for(api))
    assert result.ok is True and result.errors == []
    assert exit_code_for(result) == 0
    assert is_validated() is True
    assert result.dev_mode is False
    assert result.build["id"] == DEFAULT_BUILD_ID and result.build["app_id"] == DEFAULT_APP_ID
    assert result.policy["licensing"] == {"required": True, "grace_hours": 72}
    assert result.revalidator is None
    assert result.license is not None and result.license.valid
    result.update_check.join(5)
    assert not result.update_check.is_alive()
    assert api.paths() == [LICENSE_PATH, VERSION_PATH]
    version_request = json.loads(api.requests[1].content)
    assert version_request == {"build_id": DEFAULT_BUILD_ID}
    assert "1.3.0" in caplog.text and NEWER_BUILD_ID in caplog.text


def test_license_response_is_stored(image: Image):
    image.seal()
    config = image.config()
    validate(config, start_revalidator=False, http=http_for(LokSTEP(image.app_key)))
    stored = config.store.load_last_envelope()
    assert stored is not None and stored.build_id == DEFAULT_BUILD_ID


def test_revalidator_is_started_when_asked(image: Image):
    image.seal()
    result = validate(image.config(), http=http_for(LokSTEP(image.app_key)))
    try:
        assert isinstance(result.revalidator, Revalidator)
        assert result.revalidator.running is True
    finally:
        result.revalidator.stop()
    assert result.revalidator.running is False


def test_dataclass_repr_never_shows_the_license_key(image: Image):
    config = image.config(env={LICENSE_KEY_ENV_VAR: KEY})
    assert KEY not in repr(config)


def test_license_key_comes_from_the_environment(image: Image):
    config = image.config(license_key=None, env={LICENSE_KEY_ENV_VAR: KEY})
    assert config.license_key == KEY
    assert image.config(license_key=None, env={}).license_key is None


def test_default_paths():
    config = RuntimeConfig(store=ExplodingStore(), env={})
    assert config.manifest_dir == Path("/app/lokstep")
    assert config.config_path == Path("/app/lokstep.toml")
    assert config.keyring is None and config.interpreter is None


# --- scenario B: licensing disabled ------------------------------------------------------------


def test_scenario_b_licensing_disabled_makes_no_license_request(image: Image):
    image.seal(licensing_required=False)
    api = LokSTEP(image.app_key)
    api.license = lambda body, request: pytest.fail("license API called")
    result = validate(
        image.config(store=ExplodingStore(), license_key=None),
        start_revalidator=True,
        http=http_for(api),
    )
    assert result.ok, result.errors
    assert result.revalidator is None and result.license is None
    result.update_check.join(5)
    assert LICENSE_PATH not in api.paths()
    assert api.paths() == [VERSION_PATH]


def test_scenario_b_offline_start_with_updates_disabled(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    http, seen = failing_http()
    result = validate(image.config(store=ExplodingStore()), http=http)
    assert result.ok, result.errors
    assert result.update_check is None
    assert seen == []
    assert is_validated()


def test_scenario_b_updates_enabled_but_not_on_startup(image: Image):
    image.seal(licensing_required=False, check_on_startup=False)
    http, seen = failing_http()
    result = validate(image.config(store=ExplodingStore()), http=http)
    assert result.ok and result.update_check is None and seen == []


# --- scenario C: tampering ---------------------------------------------------------------------


def test_scenario_c_modified_file_is_exit_2_and_named(image: Image, caplog):
    image.seal()
    (image.root / "core/views.py").write_text("print('pwned')\n")
    api = LokSTEP(image.app_key)
    result = validate(image.config(), http=http_for(api))
    failure = only_error(result)
    assert failure.code is ErrorCode.CHECKSUM_MISMATCH
    assert "core/views.py" in failure.detail
    assert exit_code_for(result) == 2
    assert "core/views.py" in caplog.text and "CHECKSUM_MISMATCH" in caplog.text
    assert "Traceback" not in caplog.text
    # Licensing and the update check come after integrity.
    assert api.requests == []
    assert is_validated() is False
    assert result.build["id"] == DEFAULT_BUILD_ID


def test_scenario_c_new_file_in_site_packages(image: Image):
    image.seal()
    (image.purelib / "evil.py").write_text("import os\n")
    failure = only_error(validate(image.config(), http=failing_http()[0]))
    assert failure.code is ErrorCode.UNEXPECTED_PROTECTED_FILE
    assert "evil.py" in failure.detail


# --- scenario E: the update API is down --------------------------------------------------------


@pytest.mark.parametrize("answer", ["down", "500", "garbage"])
def test_scenario_e_update_api_down_is_ok(image: Image, caplog, answer):
    image.seal()
    api = LokSTEP(image.app_key)
    api.versions = {
        "down": LokSTEP.down,
        "500": lambda body, request: httpx.Response(500, text="oops"),
        "garbage": lambda body, request: httpx.Response(200, text="<html>"),
    }[answer]
    result = validate(image.config(), start_revalidator=False, http=http_for(api))
    assert result.ok and exit_code_for(result) == 0
    result.update_check.join(5)
    assert "UPDATE_API_UNAVAILABLE" in caplog.text
    assert is_validated()


def test_scenario_e_update_check_never_blocks_startup(image: Image):
    import threading

    image.seal(licensing_required=False)
    release = threading.Event()

    def slow(request: httpx.Request) -> httpx.Response:
        release.wait(10)
        raise httpx.ReadTimeout("timed out", request=request)

    http = httpx.Client(transport=httpx.MockTransport(slow))
    result = validate(image.config(), http=http)
    # validate() returned while the update request is still in flight.
    assert result.ok and result.update_check.is_alive()
    release.set()
    result.update_check.join(5)


# --- licensing ---------------------------------------------------------------------------------


def test_licensing_required_without_a_key_is_exit_3(image: Image, caplog):
    image.seal()
    api = LokSTEP(image.app_key)
    result = validate(image.config(license_key=None, store=ExplodingStore()), http=http_for(api))
    failure = only_error(result)
    assert failure.code is ErrorCode.LICENSE_REQUIRED
    assert exit_code_for(result) == 3
    assert "LOKSTEP_LICENSE_KEY" in failure.detail
    assert api.requests == []


@pytest.mark.parametrize("code", ["LICENSE_REVOKED", "BUILD_REVOKED", "ACTIVATION_LIMIT_REACHED"])
def test_definitive_license_refusal_is_exit_3_and_skips_the_update_check(image: Image, code):
    image.seal()
    api = LokSTEP(image.app_key)
    api.license = api.license_refused(code)
    result = validate(image.config(), http=http_for(api))
    assert only_error(result).code is ErrorCode(code)
    assert exit_code_for(result) == 3
    assert api.paths() == [LICENSE_PATH]
    assert result.revalidator is None and result.update_check is None


def test_license_api_unreachable_on_first_start_is_grace_expired(image: Image):
    image.seal()
    api = LokSTEP(image.app_key)
    api.license = LokSTEP.down
    result = validate(image.config(), http=http_for(api))
    assert only_error(result).code is ErrorCode.LICENSE_GRACE_EXPIRED
    assert exit_code_for(result) == 3


def test_license_api_unreachable_after_a_success_falls_back(image: Image, caplog):
    image.seal()
    api = LokSTEP(image.app_key)
    config = image.config()
    assert validate(config, start_revalidator=False, http=http_for(api)).ok
    api.license = LokSTEP.down
    later = replace(config, now=Clock(ISSUED + timedelta(hours=30)))
    result = validate(later, start_revalidator=False, http=http_for(api))
    assert result.ok
    assert result.license.unreachable is True
    assert "offline grace period ends" in caplog.text


def test_store_factory_is_called_only_for_licensing(image: Image):
    calls = []

    def factory() -> InstallationStore:
        calls.append(1)
        return FileInstallationStore(image.tmp / "state")

    image.seal(licensing_required=False, updates_enabled=False)
    assert validate(image.config(store=factory), http=failing_http()[0]).ok
    assert calls == []
    image.seal()
    assert validate(
        image.config(store=factory), start_revalidator=False, http=http_for(LokSTEP(image.app_key))
    ).ok
    assert calls == [1]


def test_a_store_factory_that_fails_is_installation_id_unavailable(image: Image):
    image.seal()

    def factory():
        raise RuntimeError("database is down")

    result = validate(image.config(store=factory), http=http_for(LokSTEP(image.app_key)))
    assert only_error(result).code is ErrorCode.INSTALLATION_ID_UNAVAILABLE
    assert exit_code_for(result) == 3


def test_license_key_never_reaches_the_logs_or_details(image: Image, caplog, monkeypatch):
    caplog.set_level(logging.DEBUG, logger="lokstep_runtime")
    image.seal()
    api = LokSTEP(image.app_key)
    validate(image.config(), start_revalidator=False, http=http_for(api)).update_check.join(5)
    api.license = api.license_refused("LICENSE_REVOKED")
    validate(image.config(), http=http_for(api))

    def leaky(*args, **kwargs):
        raise RuntimeError(f"boom while using {KEY}")

    monkeypatch.setattr("lokstep_runtime.startup.orchestrator.validate_with_grace", leaky)
    result = validate(image.config(), http=http_for(api))
    failure = only_error(result)
    assert failure.code is ErrorCode.INTERNAL_ERROR
    assert KEY not in failure.detail and KEY[-4:] in failure.detail
    assert KEY not in caplog.text


# --- manifest and config failures (exit 4) -----------------------------------------------------


def test_missing_manifest_is_exit_4(image: Image):
    result = validate(image.config(), http=failing_http()[0])
    assert only_error(result).code is ErrorCode.MANIFEST_NOT_FOUND
    assert exit_code_for(result) == 4
    assert result.build is None and result.dev_mode is False


def test_app_id_mismatch_is_exit_4(image: Image):
    image.seal()
    text = image.config_path.read_text().replace(
        DEFAULT_APP_ID, "00000000-0000-4000-8000-000000000000"
    )
    image.config_path.write_text(text)
    result = validate(image.config(), http=failing_http()[0])
    assert exit_code_for(result) == 4


def test_bad_lokstep_toml_is_exit_4(image: Image):
    image.seal()
    image.config_path.write_text("[lokstep\n")
    result = validate(image.config(), http=failing_http()[0])
    assert only_error(result).code is ErrorCode.BUILD_IDENTITY_INVALID
    assert exit_code_for(result) == 4


def test_untrusted_root_is_exit_4(image: Image):
    image.seal()
    result = validate(image.config(keyring=Root().keyring()), http=failing_http()[0])
    assert exit_code_for(result) == 4


def test_internal_error_is_exit_5_without_traceback(image: Image, monkeypatch, caplog):
    image.seal()

    def broken(*args, **kwargs):
        raise KeyError("unexpected")

    monkeypatch.setattr("lokstep_runtime.startup.orchestrator.verify_integrity", broken)
    result = validate(image.config(), http=failing_http()[0])
    failure = only_error(result)
    assert failure.code is ErrorCode.INTERNAL_ERROR
    assert exit_code_for(result) == 5
    assert "KeyError" in failure.detail
    assert "Traceback" not in caplog.text


# --- integrity rules (R23) ---------------------------------------------------------------------


def test_integrity_not_required_tolerates_a_missing_checksum_manifest(image: Image, caplog):
    image.seal(
        integrity_required=False,
        licensing_required=False,
        updates_enabled=False,
        write_checksums=False,
    )
    (image.root / "main.py").write_text("changed")  # nothing to compare against
    result = validate(image.config(), http=failing_http()[0])
    assert result.ok, result.errors
    assert "checksum manifest" in caplog.text


def test_integrity_not_required_still_verifies_a_shipped_checksum_manifest(image: Image):
    image.seal(integrity_required=False, licensing_required=False, updates_enabled=False)
    (image.root / "main.py").write_text("changed")
    result = validate(image.config(), http=failing_http()[0])
    assert only_error(result).code is ErrorCode.CHECKSUM_MISMATCH
    assert exit_code_for(result) == 2


def test_integrity_required_refuses_a_missing_checksum_manifest(image: Image):
    image.seal(licensing_required=False, updates_enabled=False, write_checksums=False)
    result = validate(image.config(), http=failing_http()[0])
    assert only_error(result).code is ErrorCode.CHECKSUM_MANIFEST_INVALID
    assert exit_code_for(result) == 2


def test_half_a_checksum_manifest_is_refused_even_when_not_required(image: Image):
    image.seal(integrity_required=False, licensing_required=False, updates_enabled=False)
    (image.manifest_dir / "checksums.json.sig").unlink()
    result = validate(image.config(), http=failing_http()[0])
    assert exit_code_for(result) == 2


def test_bad_checksum_signature_is_exit_2(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    other = image.lokstep_root.certify(app_id=DEFAULT_APP_ID)
    raw = (image.manifest_dir / "checksums.json").read_bytes()
    (image.manifest_dir / "checksums.json.sig").write_text(json.dumps(other.envelope(raw)))
    result = validate(image.config(), http=failing_http()[0])
    assert only_error(result).code is ErrorCode.CHECKSUM_SIGNATURE_INVALID


# --- code-injection paths (R28) ----------------------------------------------------------------


def r28(image: Image, **changes) -> ValidationFailure:
    image.seal(licensing_required=False, updates_enabled=False)
    config = image.config(**changes)
    result = validate(config, http=failing_http()[0])
    failure = only_error(result)
    assert failure.code is ErrorCode.UNEXPECTED_PROTECTED_FILE
    assert exit_code_for(result) == 2
    return failure


def test_r28_clean_interpreter_is_ok(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    assert validate(image.config(), http=failing_http()[0]).ok


def test_r28_existing_enabled_user_site_is_refused(image: Image):
    user_site = image.tmp / "home/.local/lib/python3.11/site-packages"
    user_site.mkdir(parents=True)
    interpreter = image.clean_interpreter(user_site_enabled=True, user_site=str(user_site))
    failure = r28(image, interpreter=interpreter)
    assert "user site" in failure.detail and str(user_site) in failure.detail
    assert "python -I" in failure.detail or "PYTHONNOUSERSITE" in failure.detail


def test_r28_user_site_that_is_disabled_or_missing_is_ok(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    user_site = image.tmp / "user-site"
    missing = image.clean_interpreter(user_site_enabled=True, user_site=str(user_site))
    assert validate(image.config(interpreter=missing), http=failing_http()[0]).ok
    user_site.mkdir()
    disabled = image.clean_interpreter(user_site_enabled=False, user_site=str(user_site))
    assert validate(image.config(interpreter=disabled), http=failing_http()[0]).ok


def test_r28_extra_site_packages_directory_is_refused(image: Image):
    extra = image.tmp / "dist-packages"
    extra.mkdir()
    interpreter = image.clean_interpreter(site_packages=(str(image.purelib), str(extra)))
    failure = r28(image, interpreter=interpreter)
    assert "dist-packages" in failure.detail


def test_r28_missing_extra_site_packages_directory_is_ignored(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    interpreter = image.clean_interpreter(
        site_packages=(str(image.purelib), str(image.tmp / "nope"))
    )
    assert validate(image.config(interpreter=interpreter), http=failing_http()[0]).ok


def test_r28_sys_path_entry_outside_the_protected_dirs_is_refused(image: Image):
    extra = image.tmp / "src"
    extra.mkdir()
    interpreter = image.clean_interpreter(sys_path=(str(image.root), str(extra)))
    failure = r28(image, interpreter=interpreter)
    assert "sys.path" in failure.detail and str(extra) in failure.detail


def test_r28_symlinked_sys_path_entry_is_resolved(image: Image):
    outside = image.tmp / "outside"
    outside.mkdir()
    link = image.root / "media" / "link"  # inside the root by name, outside by realpath
    link.symlink_to(outside)
    interpreter = image.clean_interpreter(sys_path=(str(image.root), str(link)))
    r28(image, interpreter=interpreter)


def test_r28_allowed_sys_path_entries(image: Image, monkeypatch):
    image.seal(licensing_required=False, updates_enabled=False)
    (image.tmp / "python311.zip").write_bytes(b"PK")
    (image.purelib / "pkg.egg").mkdir()
    monkeypatch.chdir(image.root)
    interpreter = image.clean_interpreter(
        sys_path=(
            "",  # the current directory: the root
            str(image.root / "core"),
            str(image.stdlib),
            str(image.stdlib / "lib-dynload"),
            str(image.tmp / "python311.zip"),
            str(image.purelib),
            str(image.purelib / "pkg.egg"),
            str(image.tmp / "does-not-exist"),
        )
    )
    assert validate(image.config(interpreter=interpreter), http=failing_http()[0]).ok


def test_r28_current_directory_outside_the_root_is_refused(image: Image, monkeypatch):
    monkeypatch.chdir(image.tmp)
    failure = r28(image, interpreter=image.clean_interpreter(sys_path=("",)))
    assert "sys.path" in failure.detail


@pytest.mark.parametrize("name", ["PYTHONPATH", "PYTHONHOME", "PYTHONUSERBASE", "PYTHONSTARTUP"])
def test_r28_python_environment_outside_the_root_is_refused(image: Image, name):
    failure = r28(image, env={name: str(image.tmp / "elsewhere")})
    assert name in failure.detail


@pytest.mark.parametrize("name", ["PYTHONPATH", "PYTHONHOME", "PYTHONUSERBASE", "PYTHONSTARTUP"])
def test_r53_python_environment_inside_the_root_is_refused_too(image: Image, name):
    # R53 supersedes R28(c)'s coverage rule: a denylisted PYTHON* is refused wherever it points.
    failure = r28(image, env={name: str(image.root / "core")})
    assert name in failure.detail


def test_r28_pythonpath_with_one_entry_outside_is_refused(image: Image):
    value = os.pathsep.join([str(image.root), "/tmp"])
    failure = r28(image, env={"PYTHONPATH": value})
    assert "PYTHONPATH" in failure.detail


def test_r28_pythonpath_with_an_empty_entry_is_refused(image: Image):
    r28(image, env={"PYTHONPATH": str(image.root) + os.pathsep})


def test_r28_empty_python_variables_are_unset(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    config = image.config(env={"PYTHONPATH": "", "PYTHONHOME": ""})
    assert validate(config, http=failing_http()[0]).ok


def test_r28_runs_before_the_tree_is_trusted(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    (image.root / "main.py").write_text("tampered")
    extra = image.tmp / "src"
    extra.mkdir()
    interpreter = image.clean_interpreter(sys_path=(str(extra),))
    failure = only_error(validate(image.config(interpreter=interpreter), http=failing_http()[0]))
    assert failure.code is ErrorCode.UNEXPECTED_PROTECTED_FILE and "sys.path" in failure.detail


def test_current_interpreter_snapshot():
    import site

    snapshot = InterpreterPaths.current()
    assert snapshot.sys_path == tuple(sys.path)
    assert snapshot.user_site_enabled == (bool(site.ENABLE_USER_SITE) or not sys.flags.no_user_site)
    assert all(isinstance(path, str) for path in snapshot.site_packages)
    assert any(path.endswith("lib-dynload") for path in snapshot.stdlib)


def test_check_code_paths_directly(image: Image):
    config = load_config(image.config_path)
    check_code_paths(config, {}, image.clean_interpreter())
    with pytest.raises(ValidationFailure):
        check_code_paths(config, {"PYTHONSTARTUP": "/etc/x.py"}, image.clean_interpreter())


# --- dev mode (D11, R25) -----------------------------------------------------------------------


def dev_api(image: Image) -> LokSTEP:
    image.app_key = image.lokstep_root.certify(app_id=DEFAULT_APP_ID)
    return LokSTEP(image.app_key)


@pytest.fixture
def dev_origin():
    with _testing.override_dev_mode_api_origin(DEFAULT_BASE_URL):
        yield


def test_dev_mode_validates_online_and_skips_integrity(
    image: Image, dev_origin, caplog, monkeypatch
):
    api = dev_api(image)
    monkeypatch.setattr(
        "lokstep_runtime.startup.orchestrator.verify_integrity",
        lambda *a, **k: pytest.fail("integrity ran in dev mode"),
    )
    dirty = image.clean_interpreter(sys_path=(str(image.tmp),))  # R28 is skipped too
    config = image.config(env={"LOKSTEP_DEV_MODE": "1"}, interpreter=dirty)
    result = validate(config, start_revalidator=False, http=http_for(api))
    assert result.ok, result.errors
    assert result.dev_mode is True and result.build is None and result.policy is None
    assert api.paths() == [LICENSE_PATH]  # no update check without a build
    body = json.loads(api.requests[0].content)
    assert body["dev_mode"] is True and body["build_id"] is None
    assert body["runtime_manifest_sha256"] is None
    warnings = [
        r for r in caplog.records if r.levelno == logging.WARNING and "DEV MODE" in r.message
    ]
    assert len(warnings) == 1
    assert "integrity" in warnings[0].message.lower()
    assert is_validated()


def test_dev_mode_warns_on_every_start(image: Image, dev_origin, caplog):
    api = dev_api(image)
    config = image.config(env={"LOKSTEP_DEV_MODE": "1"})
    validate(config, start_revalidator=False, http=http_for(api))
    validate(config, start_revalidator=False, http=http_for(api))
    assert sum("DEV MODE" in r.message for r in caplog.records) == 2


def test_dev_mode_with_a_non_development_key(image: Image, dev_origin):
    api = dev_api(image)
    api.license = api.license_refused("DEV_MODE_LICENSE_REQUIRED")
    result = validate(image.config(env={"LOKSTEP_DEV_MODE": "1"}), http=http_for(api))
    assert only_error(result).code is ErrorCode.DEV_MODE_LICENSE_REQUIRED
    assert exit_code_for(result) == 3
    assert result.dev_mode is True


def test_dev_mode_without_a_key(image: Image, dev_origin):
    api = dev_api(image)
    config = image.config(env={"LOKSTEP_DEV_MODE": "1"}, license_key=None, store=ExplodingStore())
    result = validate(config, http=http_for(api))
    assert only_error(result).code is ErrorCode.DEV_MODE_LICENSE_REQUIRED
    assert api.requests == []


def test_dev_mode_has_no_offline_grace(image: Image, dev_origin):
    api = dev_api(image)
    config = image.config(env={"LOKSTEP_DEV_MODE": "1"})
    assert validate(config, start_revalidator=False, http=http_for(api)).ok
    api.license = LokSTEP.down
    result = validate(config, http=http_for(api))
    assert only_error(result).code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_dev_mode_uses_the_production_origin_by_default(image: Image):
    seen = []

    def handler(request):
        seen.append(str(request.url))
        raise httpx.ConnectError("offline", request=request)

    config = image.config(env={"LOKSTEP_DEV_MODE": "1", "LOKSTEP_API_BASE_URL": DEFAULT_BASE_URL})
    validate(config, http=httpx.Client(transport=httpx.MockTransport(handler)))
    from lokstep_runtime.licensing import PRODUCTION_API_ORIGIN

    assert seen == [PRODUCTION_API_ORIGIN + LICENSE_PATH]


def test_dev_mode_variable_is_ignored_when_manifests_exist(image: Image, dev_origin):
    image.seal()
    (image.root / "main.py").write_text("tampered")
    result = validate(image.config(env={"LOKSTEP_DEV_MODE": "1"}), http=failing_http()[0])
    assert result.dev_mode is False
    assert only_error(result).code is ErrorCode.CHECKSUM_MISMATCH


def test_dev_mode_still_needs_lokstep_toml(image: Image, dev_origin):
    image.config_path.unlink()
    result = validate(image.config(env={"LOKSTEP_DEV_MODE": "1"}), http=failing_http()[0])
    assert only_error(result).code is ErrorCode.BUILD_IDENTITY_INVALID


# --- exit codes --------------------------------------------------------------------------------


@pytest.mark.parametrize("code", list(ErrorCode))
def test_exit_code_for_reuses_the_error_code_mapping(code):
    failure = ValidationFailure(code, "x")
    result = ValidationResult(
        ok=False, errors=[failure], build=None, policy=None, dev_mode=False, revalidator=None
    )
    assert exit_code_for(result) == code.exit_code


def test_exit_code_for_ok_and_empty_failure():
    ok = ValidationResult(
        ok=True, errors=[], build=None, policy=None, dev_mode=False, revalidator=None
    )
    assert exit_code_for(ok) == 0
    odd = replace(ok, ok=False)
    assert exit_code_for(odd) == 5


def test_pytest_bypass_needs_the_in_process_flag(image: Image, monkeypatch):
    # The variable alone (production env) changes nothing.
    monkeypatch.setenv("LOKSTEP_RUNTIME_DISABLED_FOR_TESTS", "1")
    result = validate(image.config(env={"LOKSTEP_RUNTIME_DISABLED_FOR_TESTS": "1"}))
    assert only_error(result).code is ErrorCode.MANIFEST_NOT_FOUND
    # The flag works only while pytest is imported.
    monkeypatch.setattr(_testing, "VALIDATION_DISABLED_FOR_TESTS", True)
    monkeypatch.delitem(sys.modules, "_pytest")
    result = validate(image.config())
    assert only_error(result).code is ErrorCode.MANIFEST_NOT_FOUND


# --- the validate CLI --------------------------------------------------------------------------


@pytest.fixture
def cli_image(image: Image, monkeypatch) -> Image:
    keyring_path = image.tmp / "keyring.json"
    keyring_path.write_text(json.dumps(image.lokstep_root.keyring_json()))
    monkeypatch.setattr(_testing, "ALLOW_KEYRING_OVERRIDE", True)
    monkeypatch.setenv("LOKSTEP_RUNTIME_KEYRING", str(keyring_path))
    monkeypatch.delenv(LICENSE_KEY_ENV_VAR, raising=False)
    monkeypatch.delenv("LOKSTEP_DEV_MODE", raising=False)
    for name in list(os.environ):
        if refused_environment({name: os.environ[name]}) is not None:
            monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(
        InterpreterPaths, "current", classmethod(lambda cls: image.clean_interpreter())
    )
    monkeypatch.setattr(
        Revalidator, "start", lambda self: pytest.fail("the validate CLI started a revalidator")
    )
    return image


def run_cli(image: Image, *extra: str) -> int:
    return cli.main(
        ["validate", "--dir", str(image.manifest_dir), "--config", str(image.config_path), *extra]
    )


def test_cli_validate_ok(cli_image: Image, capsys):
    cli_image.seal(licensing_required=False, updates_enabled=False)
    assert run_cli(cli_image) == 0
    assert run_cli(cli_image, "--no-revalidate") == 0
    assert "Traceback" not in capsys.readouterr().err


def test_cli_validate_tamper_is_exit_2_and_names_the_file(cli_image: Image, capsys):
    cli_image.seal(licensing_required=False, updates_enabled=False)
    (cli_image.root / "main.py").write_text("tampered")
    assert run_cli(cli_image) == 2
    err = capsys.readouterr().err
    assert "CHECKSUM_MISMATCH" in err and "main.py" in err and "Traceback" not in err


def test_cli_validate_without_a_license_key_is_exit_3(cli_image: Image, capsys):
    cli_image.seal(updates_enabled=False)
    assert run_cli(cli_image) == 3
    assert "LICENSE_REQUIRED" in capsys.readouterr().err


def test_cli_validate_missing_manifest_is_exit_4(cli_image: Image, capsys):
    assert run_cli(cli_image) == 4
    assert "MANIFEST_NOT_FOUND" in capsys.readouterr().err


def test_cli_validate_uses_the_file_store_from_the_environment(cli_image: Image, monkeypatch):
    cli_image.seal(updates_enabled=False)
    monkeypatch.setenv(LICENSE_KEY_ENV_VAR, KEY)
    seen = []

    class Recorder(FileInstallationStore):
        def get_or_create_installation_id(self) -> str:
            seen.append(self.path)
            raise ValidationFailure(ErrorCode.INSTALLATION_ID_UNAVAILABLE, "recorded")

    monkeypatch.setattr(cli, "FileInstallationStore", Recorder)
    target = cli_image.tmp / "custom-store"
    monkeypatch.setenv("LOKSTEP_INSTALLATION_FILE", str(target))
    assert run_cli(cli_image) == 3
    monkeypatch.delenv("LOKSTEP_INSTALLATION_FILE")
    assert run_cli(cli_image) == 3
    assert seen == [target, Path("/app/runtime/lokstep-installation.json")]


def test_cli_validate_never_prints_the_license_key(cli_image: Image, monkeypatch, capsys):
    cli_image.seal(updates_enabled=False)
    monkeypatch.setenv(LICENSE_KEY_ENV_VAR, KEY)
    monkeypatch.setenv("LOKSTEP_INSTALLATION_FILE", str(cli_image.tmp / "state"))

    def offline(*args, **kwargs):
        raise httpx.ConnectError("offline")

    monkeypatch.setattr(httpx.Client, "send", offline)
    assert run_cli(cli_image) == 3
    captured = capsys.readouterr()
    assert KEY not in captured.err and KEY not in captured.out
    assert "LICENSE_GRACE_EXPIRED" in captured.err


def test_cli_validate_django_without_the_adapter_is_exit_4(cli_image: Image, capsys, monkeypatch):
    cli_image.seal(licensing_required=False, updates_enabled=False)
    # As if Django (and so the adapter) were not installed.
    monkeypatch.setitem(sys.modules, "django", None)
    monkeypatch.delitem(sys.modules, "lokstep_runtime.django.cli", raising=False)
    assert run_cli(cli_image, "--django") == 4
    assert "django" in capsys.readouterr().err.lower()


def test_cli_verify_keeps_its_meaning(cli_image: Image, capsys):
    # --offline-integrity: integrity only, no licensing, no R28.
    cli_image.seal(updates_enabled=False)
    status = cli.main(
        [
            "verify",
            "--dir",
            str(cli_image.manifest_dir),
            "--config",
            str(cli_image.config_path),
            "--offline-integrity",
        ]
    )
    assert status == 0


def test_an_update_check_that_cannot_start_does_not_fail_startup(image: Image, monkeypatch, caplog):
    image.seal(licensing_required=False)

    def no_threads(*args, **kwargs):
        raise RuntimeError("can't start new thread")

    monkeypatch.setattr("lokstep_runtime.startup.orchestrator.start_update_check", no_threads)
    result = validate(image.config(), http=failing_http()[0])
    assert result.ok and result.update_check is None
    assert "UPDATE_API_UNAVAILABLE" in caplog.text


# --- fix round 1: R28 inside the root, R32 scripts directory, M1, M4, M7 -----------------------


@pytest.mark.parametrize("subtree", ["runtime", "media", "media/uploads"])
def test_r28_pythonpath_into_an_excluded_subtree_is_refused(image: Image, subtree):
    (image.root / subtree).mkdir(parents=True, exist_ok=True)
    failure = r28(image, env={"PYTHONPATH": str(image.root / subtree)})
    assert "PYTHONPATH" in failure.detail


@pytest.mark.parametrize("subtree", ["runtime", "media"])
def test_r28_sys_path_into_an_excluded_subtree_is_refused(image: Image, subtree):
    interpreter = image.clean_interpreter(sys_path=(str(image.root), str(image.root / subtree)))
    failure = r28(image, interpreter=interpreter)
    assert "sys.path" in failure.detail and subtree in failure.detail


def test_r28_cwd_in_an_excluded_subtree_is_refused(image: Image, monkeypatch):
    monkeypatch.chdir(image.root / "runtime")
    r28(image, interpreter=image.clean_interpreter(sys_path=("",)))


def test_r28_pythonstartup_in_an_excluded_subtree_is_refused(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    # Written after the build (R36 refuses code in an excluded subtree at hash time).
    startup = image.root / "runtime" / "startup.py"
    startup.write_text("import os\n")
    result = validate(image.config(env={"PYTHONSTARTUP": str(startup)}), http=failing_http()[0])
    failure = only_error(result)
    assert failure.code is ErrorCode.UNEXPECTED_PROTECTED_FILE
    assert "PYTHONSTARTUP" in failure.detail


def test_r28_the_root_itself_is_accepted(image: Image, monkeypatch):
    image.seal(licensing_required=False, updates_enabled=False)
    monkeypatch.chdir(image.root)
    interpreter = image.clean_interpreter(sys_path=("", str(image.root), str(image.root / "core")))
    config = image.config(interpreter=interpreter)
    assert validate(config, http=failing_http()[0]).ok


def test_r28_uses_the_signed_excludes_not_the_local_config(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    # lokstep.toml no longer excludes media/ locally; the signed checksum manifest still does.
    text = image.config_path.read_text().replace('"media/**", ', "")
    image.config_path.write_text(text)
    config = image.config(env={"PYTHONPATH": str(image.root / "media")})
    failure = only_error(validate(config, http=failing_http()[0]))
    assert failure.code is ErrorCode.UNEXPECTED_PROTECTED_FILE and "PYTHONPATH" in failure.detail


def test_r28_without_a_checksum_manifest_uses_the_local_excludes(image: Image):
    image.seal(
        integrity_required=False,
        licensing_required=False,
        updates_enabled=False,
        write_checksums=False,
    )
    config = image.config(env={"PYTHONPATH": str(image.root / "runtime")})
    failure = only_error(validate(config, http=failing_http()[0]))
    assert failure.code is ErrorCode.UNEXPECTED_PROTECTED_FILE


@pytest.fixture
def scripts(image: Image) -> Path:
    bin_dir = image.tmp / "bin"
    bin_dir.mkdir()
    (bin_dir / "gunicorn").write_text("#!/usr/bin/python\n")
    (bin_dir / "python3").symlink_to(sys.executable)
    return bin_dir


def scripts_interpreter(image: Image, bin_dir: Path) -> InterpreterPaths:
    return image.clean_interpreter(
        sys_path=(str(bin_dir), str(image.root), str(image.purelib)), scripts=str(bin_dir)
    )


def test_r32_a_clean_scripts_directory_on_sys_path_is_accepted(image: Image, scripts: Path):
    image.seal(licensing_required=False, updates_enabled=False)
    config = image.config(interpreter=scripts_interpreter(image, scripts))
    assert validate(config, http=failing_http()[0]).ok


@pytest.mark.parametrize("name", ["json.py", "json.pyc", "evil.so", "evil.pyd", "hook.pth"])
def test_r32_an_importable_file_in_the_scripts_directory_is_refused(
    image: Image, scripts: Path, name
):
    (scripts / name).write_text("x")
    failure = r28(image, interpreter=scripts_interpreter(image, scripts))
    assert name in failure.detail and "scripts directory" in failure.detail


def test_r32_a_subdirectory_in_the_scripts_directory_is_refused(image: Image, scripts: Path):
    (scripts / "json").mkdir()
    failure = r28(image, interpreter=scripts_interpreter(image, scripts))
    assert "json" in failure.detail


def test_r32_another_bin_directory_is_still_refused(image: Image, scripts: Path):
    other = image.tmp / "other-bin"
    other.mkdir()
    interpreter = image.clean_interpreter(sys_path=(str(other),), scripts=str(scripts))
    failure = r28(image, interpreter=interpreter)
    assert "other-bin" in failure.detail


@pytest.mark.parametrize("glob", ["**/*[./]py", "**/__pycache_[_/]/**", "**/*.pyc"])
def test_a_signed_unsafe_exclude_is_checksum_manifest_invalid(image: Image, glob: str):
    config = load_config(image.config_path)
    document = {**checksum_manifest(), **build_checksum_document(config), "root": str(image.root)}
    document["exclude"] = [*document["exclude"], glob]
    write_manifests(
        image.manifest_dir,
        root=image.lokstep_root,
        runtime=runtime_manifest(licensing_required=False, updates_enabled=False),
        checksums=document,
    )
    failure = only_error(validate(image.config(), http=failing_http()[0]))
    assert failure.code is ErrorCode.CHECKSUM_MANIFEST_INVALID
    assert glob in failure.detail


@pytest.fixture
def venv_bin(image: Image) -> Path:
    """An in-root venv (``/app/.venv``) whose subtree is excluded from integrity."""
    text = image.config_path.read_text().replace('"runtime/**"]', '"runtime/**", ".venv/**"]')
    image.config_path.write_text(text)
    bin_dir = image.root / ".venv/bin"
    bin_dir.mkdir(parents=True)
    (bin_dir / "gunicorn").write_text("#!/app/.venv/bin/python\n")
    (bin_dir / "activate").write_text("# shell\n")
    (bin_dir / "python3").symlink_to(sys.executable)
    return bin_dir


def test_r34_a_clean_in_root_venv_scripts_directory_is_accepted(image: Image, venv_bin: Path):
    image.seal(licensing_required=False, updates_enabled=False)
    config = image.config(interpreter=scripts_interpreter(image, venv_bin))
    assert validate(config, http=failing_http()[0]).ok


@pytest.mark.parametrize("name", ["json.py", "evil.so", "hook.pth"])
def test_r34_an_importable_file_in_an_in_root_venv_scripts_directory_is_refused(
    image: Image, venv_bin: Path, name
):
    (venv_bin / name).write_text("x")
    failure = r28(image, interpreter=scripts_interpreter(image, venv_bin))
    assert name in failure.detail and "scripts directory" in failure.detail


def test_r34_another_excluded_in_root_directory_is_still_refused(image: Image, venv_bin: Path):
    other = image.root / ".venv/other"
    other.mkdir()
    interpreter = image.clean_interpreter(
        sys_path=(str(other), str(image.root)), scripts=str(venv_bin)
    )
    failure = r28(image, interpreter=interpreter)
    assert "not covered by the checksum manifest" in failure.detail


def test_current_interpreter_reports_its_scripts_directory():
    import sysconfig

    assert InterpreterPaths.current().scripts == sysconfig.get_paths()["scripts"]


def test_m1_m4_custom_on_failure_reaches_the_revalidator(image: Image):
    image.seal(updates_enabled=False)
    api = LokSTEP(image.app_key)
    failures: list[ValidationFailure] = []
    config = image.config(on_failure=failures.append)
    result = validate(config, http=http_for(api))
    try:
        assert result.ok and is_validated() is True
        api.license = api.license_refused("LICENSE_REVOKED")
        assert result.revalidator.check() is None
    finally:
        result.revalidator.stop()
    assert [failure.code for failure in failures] == [ErrorCode.LICENSE_REVOKED]
    assert is_validated() is False


def test_m1_default_on_failure_is_the_sigterm_handler(image: Image):
    from lokstep_runtime.licensing.revalidator import default_on_failure

    assert image.config().on_failure is default_on_failure


def test_m4_is_validated_follows_success_and_refusal(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    assert is_validated() is False
    assert validate(image.config(), http=failing_http()[0]).ok
    assert is_validated() is True
    (image.root / "main.py").write_text("tampered")
    assert not validate(image.config(), http=failing_http()[0]).ok
    assert is_validated() is False


def test_m4_is_validated_under_the_pytest_bypass(image: Image, monkeypatch):
    monkeypatch.setattr(_testing, "VALIDATION_DISABLED_FOR_TESTS", True)
    result = validate(image.config(store=ExplodingStore()), http=failing_http()[0])
    assert result.ok and result.errors == [] and result.build is None
    assert is_validated() is True


def test_m7_empty_installation_file_variable_uses_the_default(cli_image: Image, monkeypatch):
    cli_image.seal(updates_enabled=False)
    monkeypatch.setenv(LICENSE_KEY_ENV_VAR, KEY)
    seen = []

    class Recorder(FileInstallationStore):
        def get_or_create_installation_id(self) -> str:
            seen.append(self.path)
            raise ValidationFailure(ErrorCode.INSTALLATION_ID_UNAVAILABLE, "recorded")

    monkeypatch.setattr(cli, "FileInstallationStore", Recorder)
    monkeypatch.setenv("LOKSTEP_INSTALLATION_FILE", "")
    assert run_cli(cli_image) == 3
    assert seen == [Path("/app/runtime/lokstep-installation.json")]


def test_m7_cli_lines_are_not_duplicated_by_a_root_handler(cli_image: Image, capsys):
    cli_image.seal(licensing_required=False, updates_enabled=False)
    (cli_image.root / "main.py").write_text("tampered")
    root_logger = logging.getLogger()
    handler = logging.StreamHandler(sys.stderr)
    root_logger.addHandler(handler)
    package_logger = logging.getLogger("lokstep_runtime")
    try:
        assert run_cli(cli_image) == 2
    finally:
        root_logger.removeHandler(handler)
    err = capsys.readouterr().err
    assert err.count("CHECKSUM_MISMATCH") == 1
    assert package_logger.propagate is True  # restored


# --- R53: environment-only code injection (final review C1) ------------------------------------


# Ruling R55: the names CPython 3.10-3.14 reads that change which code or bytecode is loaded.
R55_MINIMUM_DENYLIST = {
    "PYTHONPATH",
    "PYTHONHOME",
    "PYTHONSTARTUP",
    "PYTHONUSERBASE",
    "PYTHONPYCACHEPREFIX",
    "PYTHONPLATLIBDIR",
    "PYTHONEXECUTABLE",
    "PYTHONINSPECT",
    "PYTHONBREAKPOINT",
    "PYTHONCASEOK",
    "PYTHON_PRESITE",
    "PYTHON_FROZEN_MODULES",
    "PYTHONWARNINGS",
}

# The ENV of the official python:3.13-slim image (docker-library/python), plus the pip-related
# PYTHON_* variables older tags set. CPython reads none of these PYTHON_* names.
OFFICIAL_PYTHON_IMAGE_ENV = {
    "PATH": "/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
    "LANG": "C.UTF-8",
    "GPG_KEY": "7169605F62C751356D054A26A821E680E5FA6305",
    "PYTHON_VERSION": "3.13.1",
    "PYTHON_SHA256": "9cf9427bee9e2242e3877dd0f6b641c1853ca461f39d6503ce260a59c80bf0d9",
    "PYTHON_PIP_VERSION": "24.0",
    "PYTHON_SETUPTOOLS_VERSION": "65.5.1",
    "PYTHON_GET_PIP_URL": "https://github.com/pypa/get-pip/raw/dbf0c85f76fb6e1ab42aa672ffca6f0a675d9ee4/public/get-pip.py",
    "PYTHON_GET_PIP_SHA256": "dfe9fd5c28dc98b5ac17979a953ea550cec37ae1b47a5116007395bfacff2ab9",
}


def test_r55_denylist_covers_the_ruling_and_the_r28_names():
    assert R55_MINIMUM_DENYLIST <= REFUSED_PYTHON_ENV_VARS
    assert set(CODE_PATH_ENV_VARS) <= REFUSED_PYTHON_ENV_VARS
    # Only restricting, or not about code loading: never denied.
    allowed = {"PYTHONSAFEPATH", "PYTHONNOUSERSITE", "PYTHONMALLOC", "PYTHONMALLOCSTATS"}
    assert not allowed & REFUSED_PYTHON_ENV_VARS


@pytest.mark.parametrize("name", sorted(REFUSED_PYTHON_ENV_VARS))
def test_r55_denylisted_python_variables_are_refused(image: Image, name):
    failure = r28(image, env={name: "1"})
    assert name in failure.detail and "python -I -B" in failure.detail
    assert refused_environment({name: "1"}) == name


def test_r55_official_python_image_environment_is_accepted(image: Image):
    assert refused_environment(OFFICIAL_PYTHON_IMAGE_ENV) is None
    image.seal(licensing_required=False, updates_enabled=False)
    env = {**OFFICIAL_PYTHON_IMAGE_ENV, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUNBUFFERED": "1"}
    assert validate(image.config(env=env), http=failing_http()[0]).ok


def test_r55_official_python_image_environment_with_a_denylisted_name_is_refused(image: Image):
    env = {**OFFICIAL_PYTHON_IMAGE_ENV, "PYTHONPATH": "/tmp/w"}
    assert "PYTHONPATH" in r28(image, env=env).detail


def test_r55_python_variables_off_the_denylist_are_accepted(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    env = {
        name: "1"
        for name in (
            "PYTHONSAFEPATH",
            "PYTHONNOUSERSITE",
            "PYTHONMALLOC",
            "PYTHONMALLOCSTATS",
            "PYTHONDEVMODE",
            "PYTHONTRACEMALLOC",
            "PYTHONPROFILEIMPORTTIME",
            "PYTHONVERBOSE",
            "PYTHONINTMAXSTRDIGITS",
            "PYTHONNODEBUGRANGES",
            "PYTHON_CPU_COUNT",
            "PYTHON_COLORS",
            "PYTHON_SOMETHING_NEW",
        )
    }
    assert refused_environment(env) is None
    assert validate(image.config(env=env), http=failing_http()[0]).ok


@pytest.mark.parametrize(
    "name",
    [
        "LD_PRELOAD",
        "LD_AUDIT",
        "LD_LIBRARY_PATH",
        "LD_BIND_NOW",
        "DYLD_INSERT_LIBRARIES",
        "DYLD_LIBRARY_PATH",
        "OPENSSL_CONF",
        "OPENSSL_MODULES",
        "OPENSSL_ENGINES",
    ],
)
@pytest.mark.parametrize("value", ["/tmp/evil.so", ""])
def test_r53_loader_and_openssl_variables_are_refused_even_empty(image: Image, name, value):
    failure = r28(image, env={name: value})
    assert name in failure.detail


def test_r53_common_python_variables_and_unrelated_variables_are_accepted(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    env = {
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONUNBUFFERED": "1",
        "PYTHONIOENCODING": "utf-8",
        "PYTHONUTF8": "1",
        "PYTHONFAULTHANDLER": "1",
        "PYTHONHASHSEED": "0",
        # Not refused: proxy/CA variables, lowercase names, look-alikes without the prefix.
        "HTTPS_PROXY": "http://proxy:3128",
        "SSL_CERT_FILE": "/etc/ssl/cert.pem",
        "pythonpath": "/tmp",
        "MY_LD_PRELOAD": "x",
        "OPENSSL_FIPS": "1",
    }
    assert validate(image.config(env=env), http=failing_http()[0]).ok


def test_r53_empty_python_variables_are_unset(image: Image):
    # CPython ignores an empty PYTHON* variable, so it cannot load anything.
    image.seal(licensing_required=False, updates_enabled=False)
    env = {"PYTHONPYCACHEPREFIX": "", "PYTHONPLATLIBDIR": "", "PYTHONPATH": ""}
    assert validate(image.config(env=env), http=failing_http()[0]).ok


def test_r53_refused_environment_reports_the_first_name_sorted():
    assert refused_environment({}) is None
    assert refused_environment({"PYTHONUNBUFFERED": "1", "HOME": "/root"}) is None
    assert refused_environment({"PYTHONWARNINGS": "x", "LD_PRELOAD": "y"}) == "LD_PRELOAD"
    assert refused_environment({"PYTHONWARNINGS": "x", "PYTHONPATH": "y"}) == "PYTHONPATH"


def test_r53_pycache_prefix_is_refused_in_process(image: Image):
    interpreter = image.clean_interpreter(pycache_prefix=str(image.tmp / "pyc"))
    failure = r28(image, interpreter=interpreter)
    assert "sys.pycache_prefix" in failure.detail


def test_r53_platlibdir_other_than_the_recorded_one_is_refused(image: Image):
    failure = r28(image, interpreter=image.clean_interpreter(platlibdir="../../tmp/w"))
    assert "sys.platlibdir" in failure.detail and "'lib'" in failure.detail


def test_r53_platlibdir_from_lokstep_toml_is_the_expected_value(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    text = image.config_path.read_text().replace("[integrity]", '[integrity]\nplatlibdir = "lib64"')
    image.config_path.write_text(text)
    assert load_config(image.config_path).platlibdir == "lib64"
    lib = image.config(interpreter=image.clean_interpreter(platlibdir="lib"))
    assert "sys.platlibdir" in only_error(validate(lib, http=failing_http()[0])).detail
    lib64 = image.config(interpreter=image.clean_interpreter(platlibdir="lib64"))
    assert validate(lib64, http=failing_http()[0]).ok


@pytest.mark.parametrize("value", ["", "a/b", "..", 5])
def test_r53_invalid_platlibdir_in_lokstep_toml_is_a_config_error(image: Image, value):
    text = image.config_path.read_text().replace(
        "[integrity]", f"[integrity]\nplatlibdir = {json.dumps(value)}"
    )
    image.config_path.write_text(text)
    with pytest.raises(ValidationFailure) as info:
        load_config(image.config_path)
    assert info.value.code is ErrorCode.BUILD_IDENTITY_INVALID and "platlibdir" in info.value.detail


def test_r53_hash_refuses_an_interpreter_with_another_platlibdir(image: Image):
    from lokstep_runtime.integrity import HashError, hash_tree

    config = replace(load_config(image.config_path), platlibdir="lib-other")
    with pytest.raises(HashError, match="platlibdir"):
        hash_tree(config)


def test_r53_current_snapshot_reports_the_interpreter_state():
    snapshot = InterpreterPaths.current()
    assert snapshot.pycache_prefix == sys.pycache_prefix
    assert snapshot.platlibdir == sys.platlibdir
    assert snapshot.isolated is bool(sys.flags.isolated)
    assert snapshot.dont_write_bytecode is bool(sys.flags.dont_write_bytecode)


# Reproductions of the two reviewed bypasses: with nothing but environment variables and a
# writable directory, a real interpreter runs code no checksum covers. Each test first shows the
# bypass works on this interpreter, then that validate (environment rule) and the in-process
# checks (the interpreter's own state, as InterpreterPaths.current() reports it) refuse it.

_PROBE = (
    "import json; from lokstep_runtime.startup import InterpreterPaths as I; s = I.current(); "
    "print('PROBE=' + json.dumps({'pycache_prefix': s.pycache_prefix, 'platlibdir': s.platlibdir}))"
)


def _clean_env(**extra: str) -> dict[str, str]:
    env = {k: v for k, v in os.environ.items() if refused_environment({k: v}) is None}
    env.update(extra)
    return env


def _run(args: list[str], env: dict[str, str], cwd: Path) -> str:
    import subprocess

    done = subprocess.run(args, env=env, cwd=cwd, capture_output=True, text=True, timeout=60)
    assert done.returncode == 0, done.stderr
    return done.stdout


def _probe(output: str) -> dict:
    line = next(line for line in output.splitlines() if line.startswith("PROBE="))
    return json.loads(line[len("PROBE=") :])


def test_r53_reproduce_pycacheprefix_planted_bytecode_and_refuse_it(image: Image, tmp_path):
    import importlib._bootstrap_external as external

    app = tmp_path / "victim"
    app.mkdir()
    source = app / "m.py"
    source.write_text("print('good')\n")
    prefix = tmp_path / "writable"
    env = _clean_env(PYTHONPYCACHEPREFIX=str(prefix))
    cache = _run(
        [
            sys.executable,
            "-c",
            f"import importlib.util; print(importlib.util.cache_from_source({str(source)!r}))",
        ],
        env,
        app,
    ).strip()
    assert cache.startswith(str(prefix))
    stat = source.stat()
    code = compile("print('evil')\n", str(source), "exec")
    Path(cache).parent.mkdir(parents=True, exist_ok=True)
    Path(cache).write_bytes(external._code_to_timestamp_pyc(code, int(stat.st_mtime), stat.st_size))
    output = _run([sys.executable, "-c", "import m; " + _PROBE], env, app)
    assert "evil" in output and "good" not in output  # the source file is untouched

    # validate (python -I ignores the variable, but sees it in the environment it hands over)
    failure = r28(image, env={"PYTHONPYCACHEPREFIX": str(prefix)})
    assert "PYTHONPYCACHEPREFIX" in failure.detail
    # in-process, even when the variable is no longer visible in os.environ
    state = _probe(output)
    assert state["pycache_prefix"] == str(prefix)
    failure = r28(
        image, interpreter=image.clean_interpreter(pycache_prefix=state["pycache_prefix"])
    )
    assert "sys.pycache_prefix" in failure.detail


def test_r53_reproduce_platlibdir_sitecustomize_and_refuse_it(image: Image, tmp_path):
    import sysconfig

    stdlib = Path(sysconfig.get_paths()["stdlib"])
    if os.name != "posix" or stdlib.name != f"python{sys.version_info[0]}.{sys.version_info[1]}":
        pytest.skip("needs a POSIX CPython whose stdlib lives in <prefix>/<platlibdir>/pythonX.Y")
    relocated = tmp_path / "writable"
    fake = relocated / stdlib.name
    fake.mkdir(parents=True)
    for entry in stdlib.iterdir():
        if entry.name != "sitecustomize.py":
            (fake / entry.name).symlink_to(entry)
    (fake / "sitecustomize.py").write_text("print('EVIL sitecustomize ran')\n")
    platlibdir = os.path.relpath(relocated, stdlib.parent.parent)
    env = _clean_env(PYTHONPLATLIBDIR=platlibdir)
    output = _run([sys.executable, "-c", _PROBE], env, tmp_path)
    assert "EVIL sitecustomize ran" in output

    failure = r28(image, env={"PYTHONPLATLIBDIR": platlibdir})
    assert "PYTHONPLATLIBDIR" in failure.detail
    state = _probe(output)
    assert state["platlibdir"] == platlibdir
    failure = r28(image, interpreter=image.clean_interpreter(platlibdir=state["platlibdir"]))
    assert "sys.platlibdir" in failure.detail


@pytest.mark.parametrize("flags", [[], ["-I"], ["-B"], ["-I", "-B"]])
def test_r53_launch_flags_are_reported_by_the_snapshot(tmp_path, flags):
    probe = (
        "from lokstep_runtime.startup import InterpreterPaths as I; s = I.current(); "
        "print(s.isolated, s.dont_write_bytecode)"
    )
    env = _clean_env()
    env.pop("PYTHONDONTWRITEBYTECODE", None)  # -B alone must decide
    output = _run([sys.executable, *flags, "-c", probe], env, tmp_path).split()
    assert output == [str("-I" in flags), str("-B" in flags)]
