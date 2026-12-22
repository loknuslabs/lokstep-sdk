"""``lokstep-runtime validate --django``: the Django store factory (design §10).

The container entrypoint (and the ``init``/migration role) runs, in this order:

1. manifest, certificate chain, code paths (R28) and integrity: no Django, no database. The app's
   code is not even imported yet;
2. only when the policy requires licensing, the orchestrator calls the factory below, which puts
   the (just verified) app root on ``sys.path`` (``python -I`` leaves it off), runs
   ``django.setup()`` and ``migrate lokstep_runtime``: only the runtime's own migration, whose files
   integrity just verified;
3. licensing, with the installation ID in the database (``DjangoInstallationStore``);
4. exit. The app's own ``migrate`` is the next entrypoint step, never this one.

If licensing is not required the factory is never called: no Django setup, no database, no
migration.

Importing this module imports nothing from Django (fix round 1, M2): Django is imported inside the
factory, after integrity. A missing Django is a usage error (exit 4) found with ``find_spec``,
which locates the package without running it.
"""

from __future__ import annotations

import importlib.util
import os
import sys
from collections.abc import Callable, Mapping
from pathlib import Path

from lokstep_runtime.cli import UsageError, reattach_cli_log_handler
from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.installation import InstallationStore
from lokstep_runtime.integrity import load_config
from lokstep_runtime.startup.orchestrator import DEFAULT_CONFIG_PATH

__all__ = ["SETTINGS_ENV_VAR", "store_factory"]

SETTINGS_ENV_VAR = "DJANGO_SETTINGS_MODULE"


def _unavailable(detail: str) -> ValidationFailure:
    return ValidationFailure(ErrorCode.INSTALLATION_ID_UNAVAILABLE, detail)


def _put_root_on_sys_path(config_path: Path) -> None:
    """Make the verified app root importable (``python -I`` has neither cwd nor PYTHONPATH)."""
    root = os.path.realpath(os.fspath(load_config(config_path).root))
    if root not in (os.path.realpath(entry or os.curdir) for entry in sys.path):
        sys.path.insert(0, root)


def _setup() -> None:
    import django
    from django.apps import apps

    try:
        if not apps.ready:
            django.setup()
    finally:
        # The CLI owns stderr: setup applies the project's LOGGING (before loading the apps, so
        # also when loading them fails), which may disable the runtime's logger or replace its
        # handlers; refusal lines must still reach stderr.
        reattach_cli_log_handler()


def store_factory(
    env: Mapping[str, str], *, config_path: Path | None = None
) -> Callable[[], InstallationStore]:
    """
    The ``--django`` store: a factory the orchestrator calls only when licensing runs, after
    integrity passed. Raises ``UsageError`` (exit 4) at once when ``DJANGO_SETTINGS_MODULE`` is
    unset; nothing else happens before the factory is called.
    """
    if importlib.util.find_spec("django") is None:
        raise UsageError(
            "--django needs Django and the Django adapter; install "
            "loknuslabs-lokstep-runtime[django]"
        )
    if not env.get(SETTINGS_ENV_VAR):
        raise UsageError(f"--django needs {SETTINGS_ENV_VAR} (the project's settings module)")
    config = Path(config_path) if config_path is not None else DEFAULT_CONFIG_PATH

    def open_store() -> InstallationStore:
        os.environ.setdefault(SETTINGS_ENV_VAR, env[SETTINGS_ENV_VAR])
        try:
            _put_root_on_sys_path(config)
            _setup()
        except ValidationFailure:
            raise
        except Exception as error:
            raise _unavailable(
                f"Django could not be set up with {SETTINGS_ENV_VAR}="
                f"{env[SETTINGS_ENV_VAR]!r} ({type(error).__name__})"
            ) from None

        from django.core.management import call_command

        from lokstep_runtime.django.installation_store import DjangoInstallationStore

        store = DjangoInstallationStore()
        try:
            # Only the runtime's app: the project's migrations run after validation succeeds.
            call_command(
                "migrate", "lokstep_runtime", interactive=False, verbosity=0, database=store.alias
            )
        except Exception as error:
            raise _unavailable(
                f"`migrate lokstep_runtime` failed on database {store.alias!r} "
                f"({type(error).__name__})"
            ) from None
        return store

    return open_store
