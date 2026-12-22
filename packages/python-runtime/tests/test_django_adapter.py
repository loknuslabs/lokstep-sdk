"""The Django adapter (Task 17): the database installation store, ``validate --django`` in the
design §10 order, ``guard()`` and its fork and Celery hooks, and the ``lokstep_validate`` command.

Django is a test-only dependency (``pip install -e '.[test]'``); without it this module is skipped.
The project in ``tests/django_project`` uses SQLite **files**: every test gets fresh ones
(``db_files``), so threads (each with its own Django connection) and separate processes share one
real database, as replicas share one in production.
"""

from __future__ import annotations

import importlib
import json
import logging
import os
import subprocess
import sys
import textwrap
import threading
from datetime import timedelta
from pathlib import Path

import httpx
import pytest

django = pytest.importorskip("django")

TESTS_DIR = Path(__file__).resolve().parent
if "DJANGO_SETTINGS_MODULE" not in os.environ:
    # Only for setup: the tests that need the variable set it themselves.
    os.environ["DJANGO_SETTINGS_MODULE"] = "django_project.settings"
    django.setup()
    del os.environ["DJANGO_SETTINGS_MODULE"]
else:  # pragma: no cover
    django.setup()

from django.core.management import call_command
from django.db import connections
from django.db.backends.base.base import BaseDatabaseWrapper
from django.test import override_settings
from helpers import DEFAULT_APP_ID
from test_orchestrator import (  # noqa: F401  (fixtures are used by name)
    ISSUED,
    KEY,
    LICENSE_PATH,
    OFFICIAL_PYTHON_IMAGE_ENV,
    Image,
    LokSTEP,
    cli_image,
    fresh_process,
    http_for,
    image,
    run_cli,
)

from lokstep_runtime import ErrorCode, ValidationFailure, _state, _testing
from lokstep_runtime.django import (
    celery_worker_init,
    celery_worker_process_init,
    guard,
    post_fork,
)
from lokstep_runtime.django.installation_store import DjangoInstallationStore
from lokstep_runtime.django.models import Installation
from lokstep_runtime.installation import StoredEnvelope
from lokstep_runtime.licensing.revalidator import Revalidator, default_on_failure
from lokstep_runtime.startup import LICENSE_KEY_ENV_VAR

# The guard submodule: the package attribute ``lokstep_runtime.django.guard`` is the function.
guard_module = importlib.import_module("lokstep_runtime.django.guard")

ENVELOPE = StoredEnvelope(
    raw={"payload": {"valid": True}, "kid": "k", "alg": "Ed25519", "signature": "s"},
    build_id="11111111-2222-4333-8444-555555555555",
    installation_id="placeholder",
    issued_at=ISSUED,
    received_at=ISSUED + timedelta(seconds=3),
)


def _close_all() -> None:
    for connection in connections.all():
        connection.close()


@pytest.fixture(autouse=True)
def db_files(tmp_path: Path):
    """Fresh SQLite files for ``default`` and ``other``, empty (no tables) until migrated."""
    _close_all()
    saved = {alias: connections[alias].settings_dict["NAME"] for alias in ("default", "other")}
    for alias in saved:
        # The same dict object every thread's connection is created from.
        connections[alias].settings_dict["NAME"] = str(tmp_path / f"{alias}.sqlite3")
    yield tmp_path
    _close_all()
    for alias, name in saved.items():
        connections[alias].settings_dict["NAME"] = name


@pytest.fixture(autouse=True)
def fresh_guard(monkeypatch):
    guard_module._reset_for_tests()
    monkeypatch.setattr(sys, "path", list(sys.path))  # validate --django adds the app root
    yield
    guard_module._reset_for_tests()


def migrate(database: str = "default") -> None:
    call_command("migrate", "lokstep_runtime", interactive=False, verbosity=0, database=database)


def tables(database: str = "default") -> set[str]:
    with connections[database].cursor() as cursor:
        return set(connections[database].introspection.table_names(cursor))


def applied_migrations(database: str = "default") -> set[tuple[str, str]]:
    if "django_migrations" not in tables(database):
        return set()
    with connections[database].cursor() as cursor:
        cursor.execute("SELECT app, name FROM django_migrations")
        return set(cursor.fetchall())


# --- the installation store --------------------------------------------------------------------


def test_installation_id_is_created_once_and_reused():
    migrate()
    store = DjangoInstallationStore()
    first = store.get_or_create_installation_id()
    assert first == store.get_or_create_installation_id()
    assert first == DjangoInstallationStore().get_or_create_installation_id()
    assert Installation.objects.count() == 1
    row = Installation.objects.get()
    assert row.pk == 1 and row.installation_id == first and row.created_at is not None


def test_concurrent_first_starts_in_threads_converge():
    """Review focus: two replicas starting at once on a fresh DB get one installation ID."""
    migrate()
    _close_all()
    workers = 8
    barrier = threading.Barrier(workers)
    results: list[str] = []
    errors: list[BaseException] = []

    def start() -> None:
        try:
            barrier.wait()
            results.append(DjangoInstallationStore().get_or_create_installation_id())
        except BaseException as error:  # pragma: no cover - reported below
            errors.append(error)
        finally:
            connections.close_all()

    threads = [threading.Thread(target=start) for _ in range(workers)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(60)
    assert errors == []
    assert len(results) == workers and len(set(results)) == 1
    assert Installation.objects.count() == 1
    assert Installation.objects.get().installation_id == results[0]


CONCURRENT_START = textwrap.dedent(
    """
    import os, sys, time
    import django
    django.setup()
    from lokstep_runtime.django.installation_store import DjangoInstallationStore
    go = sys.argv[1]
    while not os.path.exists(go):
        time.sleep(0.001)
    print(DjangoInstallationStore().get_or_create_installation_id())
    """
)


def test_concurrent_first_starts_in_processes_converge(db_files: Path):
    migrate()
    _close_all()
    go = db_files / "go"
    env = {
        **{k: v for k, v in os.environ.items() if not k.startswith(("PYTEST_", "LOKSTEP_"))},
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONPATH": str(TESTS_DIR),
        "DJANGO_SETTINGS_MODULE": "django_project.settings",
        "LOKSTEP_TEST_DB": str(db_files / "default.sqlite3"),
    }
    processes = [
        subprocess.Popen(
            [sys.executable, "-c", CONCURRENT_START, str(go)],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        for _ in range(4)
    ]
    go.write_text("go")
    outputs = [process.communicate(timeout=120) for process in processes]
    assert [process.returncode for process in processes] == [0] * 4, outputs
    ids = {out.strip() for out, _ in outputs}
    assert len(ids) == 1
    assert Installation.objects.count() == 1
    assert Installation.objects.get().installation_id == ids.pop()


def test_losing_the_insert_race_reads_the_winner(monkeypatch):
    """The IntegrityError path, made deterministic: another replica committed after our lookup."""
    from django.db.models.query import QuerySet

    migrate()
    winner = "0f0e0d0c-0b0a-4909-8807-060504030201"
    Installation.objects.create(id=1, installation_id=winner)
    attempts: list[dict] = []
    real_lookup = DjangoInstallationStore._lookup
    real_create = QuerySet.create

    def stale_lookup(self, *, lock):
        # Every lookup before our insert ran before the winner's commit: it saw no row.
        return real_lookup(self, lock=lock) if attempts else None

    def create(self, **fields):
        attempts.append(fields)
        return real_create(self, **fields)  # raises the real IntegrityError

    monkeypatch.setattr(DjangoInstallationStore, "_lookup", stale_lookup)
    monkeypatch.setattr(QuerySet, "create", create)
    assert DjangoInstallationStore().get_or_create_installation_id() == winner
    assert len(attempts) == 1 and attempts[0]["id"] == 1
    assert Installation.objects.count() == 1


def test_select_for_update_guards_the_lookup(monkeypatch):
    migrate()
    seen = []
    real = type(Installation.objects.all()).select_for_update

    def spy(self, *args, **kwargs):
        seen.append(True)
        return real(self, *args, **kwargs)

    monkeypatch.setattr(type(Installation.objects.all()), "select_for_update", spy)
    DjangoInstallationStore().get_or_create_installation_id()
    assert seen


def test_a_corrupt_installation_id_fails_closed():
    migrate()
    Installation.objects.create(id=1, installation_id="not valid!")
    with pytest.raises(ValidationFailure) as info:
        DjangoInstallationStore().get_or_create_installation_id()
    assert info.value.code is ErrorCode.INSTALLATION_ID_UNAVAILABLE
    assert Installation.objects.get().installation_id == "not valid!"  # never replaced


def test_a_missing_table_is_installation_id_unavailable():
    with pytest.raises(ValidationFailure) as info:
        DjangoInstallationStore().get_or_create_installation_id()
    assert info.value.code is ErrorCode.INSTALLATION_ID_UNAVAILABLE
    assert "migrate lokstep_runtime" in info.value.detail


def test_envelope_round_trip():
    migrate()
    store = DjangoInstallationStore()
    assert store.load_last_envelope() is None
    installation_id = store.get_or_create_installation_id()
    envelope = StoredEnvelope(**{**ENVELOPE.__dict__, "installation_id": installation_id})
    store.save_envelope(envelope)
    assert DjangoInstallationStore().load_last_envelope() == envelope
    row = Installation.objects.get()
    assert json.loads(row.last_envelope) == envelope.to_json()
    assert row.last_envelope_received_at == envelope.received_at


def test_save_envelope_before_an_id_creates_the_row():
    migrate()
    DjangoInstallationStore().save_envelope(ENVELOPE)
    assert Installation.objects.count() == 1
    assert DjangoInstallationStore().load_last_envelope() == ENVELOPE


def test_clear_envelope_forgets_only_the_envelope():
    migrate()
    store = DjangoInstallationStore()
    installation_id = store.get_or_create_installation_id()
    store.save_envelope(ENVELOPE)
    store.clear_envelope()
    assert store.load_last_envelope() is None
    row = Installation.objects.get()
    assert row.installation_id == installation_id
    assert row.last_envelope is None and row.last_envelope_received_at is None
    store.clear_envelope()  # idempotent, and fine with no row at all
    Installation.objects.all().delete()
    store.clear_envelope()


@pytest.mark.parametrize(
    "stored",
    [
        "{not json",
        "[]",
        json.dumps({"format": 2}),
        json.dumps({**ENVELOPE.to_json(), "received_at": "yesterday"}),
        json.dumps({**ENVELOPE.to_json(), "issued_at": "1970-01-01T00:00:00Z"}),
        "x" * (1024 * 1024 + 1),
    ],
)
def test_a_corrupt_envelope_row_loads_as_none(stored: str, caplog):
    migrate()
    Installation.objects.create(id=1, installation_id="abc", last_envelope=stored)
    assert DjangoInstallationStore().load_last_envelope() is None
    assert "corrupt" in caplog.text


def test_db_alias_setting_selects_the_database():
    migrate("other")
    with override_settings(LOKSTEP_RUNTIME_DB_ALIAS="other"):
        store = DjangoInstallationStore()
        assert store.alias == "other"
        installation_id = store.get_or_create_installation_id()
    assert Installation.objects.using("other").get().installation_id == installation_id
    assert "lokstep_runtime_installation" not in tables("default")
    assert DjangoInstallationStore("default").alias == "default"


def test_the_migration_matches_the_model(capsys):
    call_command("makemigrations", "lokstep_runtime", "--check", "--dry-run", verbosity=1)
    assert "No changes detected" in capsys.readouterr().out


def test_store_satisfies_the_protocol():
    from lokstep_runtime.installation import InstallationStore

    assert isinstance(DjangoInstallationStore(), InstallationStore)


# --- validate --django: integrity first, then migrate lokstep_runtime, then licensing ----------


class Recorder:
    """Records, in order, integrity, every DB connection, migrate and the store's first use."""

    def __init__(self, monkeypatch):
        self.events: list[str] = []
        self.commands: list[tuple] = []
        from lokstep_runtime.startup import orchestrator

        real_verify = orchestrator.verify_integrity

        def verify(*args, **kwargs):
            self.events.append("integrity")
            return real_verify(*args, **kwargs)

        real_ensure = BaseDatabaseWrapper.ensure_connection

        def ensure(wrapper):
            if wrapper.connection is None:
                self.events.append(f"connect:{wrapper.alias}")
            return real_ensure(wrapper)

        from django.core import management

        real_call = management.call_command

        def command(name, *args, **kwargs):
            self.commands.append((name, args, kwargs))
            self.events.append(f"call_command:{name}:{','.join(args)}")
            return real_call(name, *args, **kwargs)

        monkeypatch.setattr(orchestrator, "verify_integrity", verify)
        monkeypatch.setattr(BaseDatabaseWrapper, "ensure_connection", ensure)
        monkeypatch.setattr(management, "call_command", command)

    def first(self, prefix: str) -> int:
        return next(i for i, event in enumerate(self.events) if event.startswith(prefix))


@pytest.fixture
def lokstep_api(cli_image: Image, monkeypatch) -> LokSTEP:
    """Route the CLI's real httpx clients to a stand-in LokSTEP."""
    holder: dict[str, LokSTEP] = {}

    def handle(self, request: httpx.Request) -> httpx.Response:
        return holder["api"].handler(request)

    monkeypatch.setattr(httpx.HTTPTransport, "handle_request", handle)
    monkeypatch.setenv(LICENSE_KEY_ENV_VAR, KEY)
    monkeypatch.setenv("DJANGO_SETTINGS_MODULE", "django_project.settings")
    cli_image.seal(updates_enabled=False)
    holder["api"] = LokSTEP(cli_image.app_key)
    return holder["api"]


def test_validate_django_runs_in_the_design_order(cli_image: Image, lokstep_api, monkeypatch):
    recorder = Recorder(monkeypatch)
    assert run_cli(cli_image, "--django") == 0
    events = recorder.events
    assert events[0] == "integrity"
    assert recorder.first("connect:") > 0
    assert recorder.first("call_command:migrate:lokstep_runtime") > 0
    assert lokstep_api.paths() == [LICENSE_PATH]
    # Exactly one command: migrate, of lokstep_runtime only, never the app's migrations.
    assert recorder.commands == [
        (
            "migrate",
            ("lokstep_runtime",),
            {"interactive": False, "verbosity": 0, "database": "default"},
        )
    ]
    assert {app for app, _ in applied_migrations()} == {"lokstep_runtime"}
    assert "demo_widget" not in tables()
    sent = json.loads(lokstep_api.requests[0].content)
    assert sent["installation_id"] == Installation.objects.get().installation_id
    assert DjangoInstallationStore().load_last_envelope() is not None


def test_validate_django_integrity_failure_never_touches_the_database(
    cli_image: Image, lokstep_api, monkeypatch, capsys
):
    recorder = Recorder(monkeypatch)
    setups = []
    monkeypatch.setattr(django, "setup", lambda *a, **k: setups.append(True))
    (cli_image.root / "main.py").write_text("tampered")
    assert run_cli(cli_image, "--django") == 2
    assert "CHECKSUM_MISMATCH" in capsys.readouterr().err
    assert recorder.events == ["integrity"]  # no connection, no migrate, no store
    assert recorder.commands == [] and setups == []
    assert lokstep_api.requests == []
    assert all(connection.connection is None for connection in connections.all())


def test_validate_django_without_licensing_does_not_migrate(cli_image: Image, monkeypatch):
    monkeypatch.setenv("DJANGO_SETTINGS_MODULE", "django_project.settings")
    cli_image.seal(licensing_required=False, updates_enabled=False)
    recorder = Recorder(monkeypatch)
    assert run_cli(cli_image, "--django") == 0
    assert recorder.commands == [] and recorder.events == ["integrity"]
    assert applied_migrations() == set()


def test_validate_django_never_runs_the_apps_migrations_on_refusal(
    cli_image: Image, lokstep_api, monkeypatch
):
    lokstep_api.license = lokstep_api.license_refused("LICENSE_REVOKED")
    assert run_cli(cli_image, "--django") == 3
    assert {app for app, _ in applied_migrations()} == {"lokstep_runtime"}


def test_validate_django_needs_a_settings_module(cli_image: Image, monkeypatch, capsys):
    cli_image.seal(licensing_required=False, updates_enabled=False)
    monkeypatch.delenv("DJANGO_SETTINGS_MODULE", raising=False)
    assert run_cli(cli_image, "--django") == 4
    assert "DJANGO_SETTINGS_MODULE" in capsys.readouterr().err


def test_validate_django_puts_the_verified_root_on_sys_path(cli_image: Image, lokstep_api):
    """``python -I`` leaves the app root off ``sys.path``; the factory adds it after integrity."""
    root = os.path.realpath(cli_image.root)
    assert root not in sys.path
    assert run_cli(cli_image, "--django") == 0
    assert sys.path[0] == root


def test_validate_django_never_prints_the_license_key(
    cli_image: Image, lokstep_api, monkeypatch, capsys, caplog
):
    caplog.set_level(logging.DEBUG)
    lokstep_api.license = lokstep_api.license_refused("LICENSE_INVALID")
    assert run_cli(cli_image, "--django") == 3
    captured = capsys.readouterr()
    assert KEY not in captured.err + captured.out + caplog.text


CLI_IN_A_FRESH_PROCESS = textwrap.dedent(
    """
    import json, sys
    from lokstep_runtime import ErrorCode, ValidationFailure, cli
    from lokstep_runtime.startup import orchestrator

    directory, mode = sys.argv[1], sys.argv[2]
    seen = {}

    def first_step(run):  # stands in for manifest + R28 + integrity
        seen["django_modules"] = sorted(
            name for name in sys.modules if name == "django" or name.startswith("django.")
        )
        seen["factory_ready"] = callable(run.config.store)
        if mode == "integrity":
            raise ValidationFailure(ErrorCode.CHECKSUM_MISMATCH, "main.py does not match")
        run.config.store()  # licensing opens the store: setup + migrate lokstep_runtime
        raise ValidationFailure(ErrorCode.LICENSE_REVOKED, "refused-by-the-test")

    orchestrator._validate = first_step
    code = cli.main(
        ["validate", "--django", "--dir", directory + "/lokstep", "--config",
         directory + "/lokstep.toml"]
    )
    print(json.dumps({"code": code, **seen}))
    """
)


def run_cli_in_a_fresh_process(tmp: Path, mode: str, settings: str):
    (tmp / "app").mkdir(exist_ok=True)
    (tmp / "lokstep.toml").write_text(
        f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\nroot = "{tmp / "app"}"\n'
    )
    env = {
        **{k: v for k, v in os.environ.items() if not k.startswith(("PYTEST_", "LOKSTEP_"))},
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONPATH": str(TESTS_DIR),
        "DJANGO_SETTINGS_MODULE": settings,
        "LOKSTEP_TEST_DB": str(tmp / "fresh.sqlite3"),
    }
    result = subprocess.run(
        [sys.executable, "-c", CLI_IN_A_FRESH_PROCESS, str(tmp), mode],
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.stdout.strip(), result.stderr
    return json.loads(result.stdout.strip().splitlines()[-1]), result.stderr


def test_no_django_module_is_loaded_before_integrity(db_files: Path):
    """M2: --django imports nothing from Django until the store is opened after integrity."""
    report, stderr = run_cli_in_a_fresh_process(db_files, "integrity", "django_project.settings")
    assert report == {"code": 2, "django_modules": [], "factory_ready": True}
    assert "CHECKSUM_MISMATCH" in stderr


def test_refusals_reach_stderr_when_the_project_logging_takes_the_logger(db_files: Path):
    """M8: setup's dictConfig replaces the logger's handlers; the CLI re-attaches its own."""
    report, stderr = run_cli_in_a_fresh_process(db_files, "open", "django_project.settings_logging")
    assert report["code"] == 3 and report["django_modules"] == []
    assert "LICENSE_REVOKED" in stderr and "refused-by-the-test" in stderr


def test_a_failed_setup_still_reaches_stderr(db_files: Path):
    """Fix round 2 (M2): setup applies LOGGING, then app loading fails; the refusal is on stderr."""
    report, stderr = run_cli_in_a_fresh_process(db_files, "open", "django_project.settings_broken")
    assert report["code"] == 3
    assert "INSTALLATION_ID_UNAVAILABLE" in stderr and "Django could not be set up" in stderr


def test_lokstep_validate_management_command(cli_image: Image, lokstep_api):
    args = ["--dir", str(cli_image.manifest_dir), "--config", str(cli_image.config_path)]
    call_command("lokstep_validate", *args)
    assert Installation.objects.count() == 1
    (cli_image.root / "main.py").write_text("tampered")
    with pytest.raises(SystemExit) as info:
        call_command("lokstep_validate", *args)
    assert info.value.code == 2


def test_cli_without_django_installed_is_exit_4(cli_image: Image, monkeypatch, capsys):
    cli_image.seal(licensing_required=False, updates_enabled=False)
    monkeypatch.setitem(sys.modules, "django", None)
    monkeypatch.delitem(sys.modules, "lokstep_runtime.django.cli")
    assert run_cli(cli_image, "--django") == 4
    assert "django" in capsys.readouterr().err.lower()


# --- guard() -----------------------------------------------------------------------------------


@pytest.fixture
def served(image: Image):
    """A licensed image, the Django store migrated, and a LokSTEP that answers."""
    migrate()
    image.seal(updates_enabled=False)
    api = LokSTEP(image.app_key)
    return image, api


def guard_config(image: Image, **changes):
    # A factory, as guard() passes: the store is opened only when licensing runs.
    return image.config(store=lambda: DjangoInstallationStore(), **changes)


@pytest.mark.parametrize(
    "flags",
    [
        {"isolated": False},
        {"dont_write_bytecode": False},
        {"isolated": False, "dont_write_bytecode": False},
    ],
)
def test_guard_refuses_a_process_not_started_with_python_I_B(served, flags, caplog):
    """R53: the wsgi/asgi entry points and Celery hooks refuse unless the server runs -I -B."""
    image, api = served
    config = guard_config(image, interpreter=image.clean_interpreter(**flags))
    with pytest.raises(SystemExit) as info:
        guard(config=config, http=http_for(api))
    assert info.value.code == 2
    assert api.requests == [] and not _state.is_validated()
    assert "UNEXPECTED_PROTECTED_FILE" in caplog.text and "python -I -B" in caplog.text


def test_r55_guard_serves_with_the_official_python_image_environment(served):
    """R55: PYTHON_VERSION, PYTHON_SHA256, ... of python:3.13-slim (and older tags) pass."""
    image, api = served
    env = {**OFFICIAL_PYTHON_IMAGE_ENV, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUNBUFFERED": "1"}
    guard(config=guard_config(image, env=env), http=http_for(api))
    assert _state.is_validated()


@pytest.mark.parametrize("name", ["PYTHONPATH", "PYTHONWARNINGS", "PYTHONPYCACHEPREFIX"])
def test_r55_guard_refuses_a_denylisted_variable_in_the_official_image_environment(
    served, name, caplog
):
    image, api = served
    env = {**OFFICIAL_PYTHON_IMAGE_ENV, name: "/tmp/w"}
    with pytest.raises(SystemExit) as info:
        guard(config=guard_config(image, env=env), http=http_for(api))
    assert info.value.code == 2
    assert api.requests == [] and not _state.is_validated()
    assert "UNEXPECTED_PROTECTED_FILE" in caplog.text and name in caplog.text


def test_guard_without_an_interpreter_snapshot_judges_this_interpreter(served, monkeypatch):
    image, api = served
    seen = []

    def current(cls):
        seen.append(cls)
        return image.clean_interpreter(isolated=False)

    monkeypatch.setattr(guard_module.InterpreterPaths, "current", classmethod(current))
    monkeypatch.setattr(
        guard_module, "_default_config", lambda **kwargs: guard_config(image, interpreter=None)
    )
    with pytest.raises(SystemExit) as info:
        guard(http=http_for(api))
    assert info.value.code == 2 and seen


def test_guard_raises_system_exit_2_on_tampering(served):
    image, api = served
    (image.root / "main.py").write_text("tampered")
    with pytest.raises(SystemExit) as info:
        guard(config=guard_config(image), http=http_for(api))
    assert info.value.code == 2
    assert api.requests == [] and not _state.is_validated()


def test_guard_raises_system_exit_3_on_a_refused_license(served):
    image, api = served
    api.license = api.license_refused("LICENSE_REVOKED")
    with pytest.raises(SystemExit) as info:
        guard(config=guard_config(image), http=http_for(api))
    assert info.value.code == 3


def test_guard_is_a_no_op_under_the_pytest_plugin(monkeypatch, tmp_path: Path):
    monkeypatch.setattr(_testing, "VALIDATION_DISABLED_FOR_TESTS", True)
    monkeypatch.setattr(
        guard_module, "validate", lambda *a, **k: pytest.fail("guard validated under pytest")
    )
    assert guard() is None
    assert guard(celery=True) is None
    post_fork(None, None)
    celery_worker_process_init()


def test_guard_validates_once_and_starts_a_revalidator(served):
    image, api = served
    guard(config=guard_config(image), http=http_for(api))
    assert _state.is_validated()
    revalidator = guard_module._active_revalidator()
    assert isinstance(revalidator, Revalidator) and revalidator.running
    guard(config=guard_config(image), http=http_for(api))
    assert api.paths() == [LICENSE_PATH]  # the second call only checked the revalidator
    assert guard_module._active_revalidator() is revalidator


def test_guard_closes_its_database_connection(served):
    image, api = served
    guard(config=guard_config(image), http=http_for(api))
    # A preloading server forks after guard(): no inherited connection for the workers to share.
    assert connections["default"].connection is None


def test_guard_is_not_satisfied_by_setting_the_flag(served):
    image, api = served
    _state.set_validated(True)  # e.g. app code calling the private setter, or validate() elsewhere
    (image.root / "main.py").write_text("tampered")
    with pytest.raises(SystemExit) as info:
        guard(config=guard_config(image), http=http_for(api))
    assert info.value.code == 2


def test_guard_validates_again_after_the_revalidator_failed(served):
    image, api = served
    guard(config=guard_config(image, on_failure=lambda failure: None), http=http_for(api))
    _state.set_validated(False)  # what a failed revalidation does
    api.license = api.license_refused("LICENSE_REVOKED")
    with pytest.raises(SystemExit) as info:
        guard(config=guard_config(image), http=http_for(api))
    assert info.value.code == 3


def test_guard_on_failure_is_injectable(served):
    image, api = served
    failures: list[ValidationFailure] = []
    guard(config=guard_config(image), http=http_for(api), on_failure=failures.append)
    revalidator = guard_module._active_revalidator()
    api.license = api.license_refused("LICENSE_REVOKED")
    assert revalidator.check() is None
    assert [failure.code for failure in failures] == [ErrorCode.LICENSE_REVOKED]
    assert not _state.is_validated()


def test_guard_default_on_failure_logs_critical_and_sigterms(monkeypatch, caplog):
    import signal

    killed = []
    monkeypatch.setattr(os, "kill", lambda pid, sig: killed.append((pid, sig)))
    config = guard_module._default_config(on_failure=None, manifest_dir=None, config_path=None)
    assert config.on_failure is default_on_failure
    config.on_failure(ValidationFailure(ErrorCode.LICENSE_REVOKED, "revoked"))
    assert killed == [(os.getpid(), signal.SIGTERM)]
    assert any(record.levelno == logging.CRITICAL for record in caplog.records)


def test_guard_default_config_uses_the_django_store_lazily(monkeypatch):
    monkeypatch.setenv(LICENSE_KEY_ENV_VAR, KEY)
    config = guard_module._default_config(on_failure=None, manifest_dir=None, config_path=None)
    assert config.manifest_dir == Path("/app/lokstep")
    assert config.config_path == Path("/app/lokstep.toml")
    assert callable(config.store) and not isinstance(config.store, DjangoInstallationStore)
    assert KEY not in repr(config)


def test_guard_never_logs_the_license_key(served, caplog):
    caplog.set_level(logging.DEBUG)
    image, api = served
    guard(config=guard_config(image), http=http_for(api))
    guard_module._reset_for_tests()
    api.license = api.license_refused("LICENSE_INVALID")
    with pytest.raises(SystemExit):
        guard(config=guard_config(image), http=http_for(api))
    assert KEY not in caplog.text


def test_guard_without_licensing_needs_no_database(image: Image):
    image.seal(licensing_required=False, updates_enabled=False)
    guard(config=guard_config(image))
    assert _state.is_validated() and guard_module._active_revalidator() is None
    assert all(connection.connection is None for connection in connections.all())
    assert applied_migrations() == set()


# --- fork safety and server hooks ------------------------------------------------------------


def test_post_fork_restarts_the_revalidator_in_the_worker(served):
    image, api = served
    guard(config=guard_config(image), http=http_for(api))
    parent = guard_module._active_revalidator()
    guard_module._pretend_forked_for_tests()  # this process now looks like a fresh child
    post_fork(object(), object())
    child = guard_module._active_revalidator()
    assert child is not parent and child.running
    assert child._lock is not parent._lock and child._stopped is not parent._stopped
    post_fork(object(), object())  # idempotent
    assert guard_module._active_revalidator() is child
    parent.stop()


def test_a_real_fork_gives_the_child_its_own_revalidator(served):
    image, api = served
    guard(config=guard_config(image), http=http_for(api))
    parent = guard_module._active_revalidator()
    read_end, write_end = os.pipe()
    pid = os.fork()
    if pid == 0:  # pragma: no cover - the child reports through the pipe
        try:
            child = guard_module._active_revalidator()
            report = {
                "validated": _state.is_validated(),
                "new": child is not None and child is not parent,
                "running": bool(child and child.running),
                "parent_running_here": parent.running,
            }
            os.write(write_end, json.dumps(report).encode())
        finally:
            os._exit(0)
    os.close(write_end)
    _, status = os.waitpid(pid, 0)
    with os.fdopen(read_end) as pipe:
        report = json.loads(pipe.read())
    assert os.waitstatus_to_exitcode(status) == 0
    assert report == {
        "validated": True,
        "new": True,
        "running": True,
        "parent_running_here": False,
    }
    assert parent.running and guard_module._active_revalidator() is parent


def test_celery_worker_init_runs_the_guard(monkeypatch):
    calls = []
    monkeypatch.setattr(guard_module, "guard", lambda **kwargs: calls.append(kwargs))
    celery_worker_init(sender=object(), signal=None)
    assert calls == [{"celery": True}]


def test_celery_worker_process_init_restarts_the_revalidator(served):
    image, api = served
    guard(config=guard_config(image), http=http_for(api), celery=True)
    parent = guard_module._active_revalidator()
    guard_module._pretend_forked_for_tests()
    celery_worker_process_init(sender=None, signal=None)
    child = guard_module._active_revalidator()
    assert child is not parent and child.running
    parent.stop()


def test_post_fork_without_a_guarded_parent_validates(image: Image, monkeypatch):
    """A worker forked from an unguarded master (no --preload) validates itself."""
    image.seal(licensing_required=False, updates_enabled=False)
    monkeypatch.setattr(guard_module, "_default_config", lambda **kwargs: guard_config(image))
    (image.root / "main.py").write_text("tampered")
    with pytest.raises(SystemExit) as info:
        post_fork(object(), object())
    assert info.value.code == 2
    with pytest.raises(SystemExit):
        celery_worker_process_init(sender=None)


# --- the core package never imports Django ---------------------------------------------------


def test_core_modules_do_not_import_django():
    code = textwrap.dedent(
        """
        import sys
        import lokstep_runtime, lokstep_runtime.cli, lokstep_runtime.startup
        import lokstep_runtime.integrity, lokstep_runtime.licensing, lokstep_runtime.installation
        import lokstep_runtime.updates, lokstep_runtime.manifest, lokstep_runtime.pytest_plugin
        import lokstep_runtime.cli as cli
        cli.build_parser().parse_args(["validate", "--django"])
        assert not [name for name in sys.modules if name == "django" or name.startswith("django.")]
        print("ok")
        """
    )
    env = {k: v for k, v in os.environ.items() if not k.startswith(("PYTEST_", "LOKSTEP_"))}
    env.pop("DJANGO_SETTINGS_MODULE", None)
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-c", code],
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
    )
    assert result.returncode == 0 and result.stdout.strip() == "ok", result.stderr


def test_the_django_package_exports_functions_without_touching_django_state():
    code = textwrap.dedent(
        """
        import sys, types
        import lokstep_runtime.django as adapter
        import lokstep_runtime.django.guard
        assert "lokstep_runtime.django.models" not in sys.modules
        assert "django.db" not in sys.modules  # no database layer, no settings needed
        for name in ("guard", "post_fork", "celery_worker_init", "celery_worker_process_init"):
            value = getattr(adapter, name)
            assert callable(value) and not isinstance(value, types.ModuleType), name
        from lokstep_runtime.django import guard
        assert not isinstance(guard, types.ModuleType)
        print("ok")
        """
    )
    env = {k: v for k, v in os.environ.items() if k != "DJANGO_SETTINGS_MODULE"}
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-c", code],
        capture_output=True,
        text=True,
        timeout=60,
        env=env,
    )
    assert result.returncode == 0 and result.stdout.strip() == "ok", result.stderr
