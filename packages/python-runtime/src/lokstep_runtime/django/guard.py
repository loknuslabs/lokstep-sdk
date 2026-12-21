"""``guard()``: refuse to serve an unvalidated build in a long-running process (design §10).

Call it in ``wsgi.py``/``asgi.py`` (before ``get_wsgi_application()``/``get_asgi_application()``,
so integrity runs before Django imports the app) and from Celery's ``worker_init``. It deliberately
does not hook ``AppConfig.ready`` or middleware.

``guard()``:

1. returns at once inside a pytest process that loaded ``lokstep_runtime.pytest_plugin``;
2. if *this module* validated the build earlier in this process (or in the process this one was
   forked from) and the validation still holds, makes sure a license revalidator runs in this
   process and returns. The process-global ``is_validated()`` flag alone is not enough: only a
   validation this module ran and recorded counts, so nothing that merely flips the flag can
   satisfy the guard;
3. otherwise refuses (``SystemExit(2)``) unless the interpreter runs with ``-I -B``
   (``sys.flags.isolated`` and ``sys.flags.dont_write_bytecode``, ruling R53), then runs
   ``startup.validate()`` in-process with the Django installation store and the
   revalidator on. On a refusal it raises ``SystemExit(exit_code)`` (2 integrity, 3 licensing,
   4 manifest/config, 5 internal).

The revalidator calls ``on_failure`` once when the license stops being valid. The default
(``default_on_failure``) logs at CRITICAL and sends ``SIGTERM`` to this process; pass your own with
``guard(on_failure=...)``.

**Forks.** A thread does not survive ``fork()``: the revalidator a gunicorn ``--preload`` master
or a Celery prefork parent started does not run in its children. This module registers an
``os.register_at_fork(after_in_child=...)`` handler that starts the child's own revalidator from
the parent's validated state (same schedule, pinned installation ID and remembered envelope; a
fresh thread, event and locks). ``post_fork(server, worker)`` (gunicorn) and
``celery_worker_process_init`` (Celery) do the same explicitly and are safe to call twice. After
validating, ``guard()`` closes the thread's database connections so a forked worker never shares
the parent's socket.

The installation store is opened only when licensing runs (after integrity), and ``guard()`` never
runs migrations: the entrypoint's ``lokstep-runtime validate --django`` did.
"""

from __future__ import annotations

import dataclasses
import logging
import os
import sys
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import httpx

from lokstep_runtime import _state, _testing
from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.installation import InstallationStore
from lokstep_runtime.licensing.revalidator import Revalidator, default_on_failure
from lokstep_runtime.manifest.loader import DEFAULT_MANIFEST_DIR
from lokstep_runtime.startup import InterpreterPaths, RuntimeConfig, exit_code_for, validate
from lokstep_runtime.startup.orchestrator import DEFAULT_CONFIG_PATH

__all__ = [
    "celery_worker_init",
    "celery_worker_process_init",
    "guard",
    "post_fork",
]

logger = logging.getLogger("lokstep_runtime")

OnFailure = Any  # Callable[[ValidationFailure], None]


@dataclass
class _Guarded:
    """A validation this module ran: the only thing that lets ``guard()`` skip validating."""

    pid: int
    revalidator: Revalidator | None
    build_id: str | None
    celery: bool


_lock = threading.RLock()
_guarded: _Guarded | None = None


def _django_store() -> InstallationStore:
    """The store factory: called by the orchestrator only when licensing runs."""
    from django.apps import apps

    if not apps.ready:
        import django

        django.setup()
    from lokstep_runtime.django.installation_store import DjangoInstallationStore

    return DjangoInstallationStore()


def _default_config(
    *, on_failure: OnFailure | None, manifest_dir: Path | str | None, config_path: Path | str | None
) -> RuntimeConfig:
    return RuntimeConfig(
        manifest_dir=Path(manifest_dir) if manifest_dir is not None else DEFAULT_MANIFEST_DIR,
        config_path=Path(config_path) if config_path is not None else DEFAULT_CONFIG_PATH,
        store=_django_store,
        on_failure=on_failure or default_on_failure,
    )


def _close_connections() -> None:
    """Close this thread's Django connections (none may be inherited by a forked worker)."""
    if "django.db" not in sys.modules:
        return
    try:
        from django.db import connections

        for connection in connections.all(initialized_only=True):
            if not connection.in_atomic_block:
                connection.close()
    except Exception as error:  # never let cleanup decide whether the process may serve
        logger.warning(
            "lokstep-runtime could not close its database connection (%s)", type(error).__name__
        )


def _continue_locked() -> bool:
    """
    True when this process is covered by a recorded validation that still holds; makes sure
    its revalidator runs here (a forked child gets its own). Caller holds ``_lock``.
    """
    record = _guarded
    if record is None or not _state.is_validated():
        return False
    revalidator = record.revalidator
    here = os.getpid()
    if revalidator is not None and (record.pid != here or not revalidator.running):
        if revalidator.failed:
            return False
        record.revalidator = revalidator.for_child_process().start()
        logger.info(
            "lokstep-runtime started the license revalidator in process %d (build %s)",
            here,
            record.build_id,
        )
    record.pid = here
    return True


def _check_launch_flags(config: RuntimeConfig, *, celery: bool) -> None:
    """
    Ruling R53: an enforced server runs under ``python -I -B``. Without ``-I`` the interpreter
    honours ``PYTHON*`` variables and the working directory on ``sys.path`` before this code ever
    runs; without ``-B`` it writes bytecode into the sealed tree. Refuse (exit 2) otherwise.
    """
    interpreter = config.interpreter or InterpreterPaths.current()
    missing = [
        flag
        for flag, present in (("-I", interpreter.isolated), ("-B", interpreter.dont_write_bytecode))
        if not present
    ]
    if not missing:
        return
    failure = ValidationFailure(
        ErrorCode.UNEXPECTED_PROTECTED_FILE,
        f"this process was not started with python {' '.join(missing)}: start the server as "
        "python -I -B -m gunicorn|uvicorn|celery ... (an unisolated interpreter imports from the "
        "working directory and honours PYTHON* variables before integrity is checked)",
    )
    logger.critical(
        "lokstep-runtime refuses to serve%s: %s: %s (exit %d)",
        " (celery worker)" if celery else "",
        failure.code.value,
        failure.detail,
        failure.code.exit_code,
    )
    raise SystemExit(failure.code.exit_code)


def _validate_locked(
    *,
    celery: bool,
    on_failure: OnFailure | None,
    config: RuntimeConfig | None,
    manifest_dir: Path | str | None,
    config_path: Path | str | None,
    http: httpx.Client | None,
) -> None:
    global _guarded
    previous, _guarded = _guarded, None
    if previous is not None and previous.revalidator is not None and previous.pid == os.getpid():
        previous.revalidator.stop()
    if config is None:
        config = _default_config(
            on_failure=on_failure, manifest_dir=manifest_dir, config_path=config_path
        )
    elif on_failure is not None:
        config = dataclasses.replace(config, on_failure=on_failure)
    _check_launch_flags(config, celery=celery)
    try:
        result = validate(config, start_revalidator=True, http=http)
    finally:
        _close_connections()
    if not result.ok:
        code = exit_code_for(result)
        failure: ValidationFailure = result.errors[0]
        logger.critical(
            "lokstep-runtime refuses to serve%s: %s (exit %d)",
            " (celery worker)" if celery else "",
            failure.code.value,
            code,
        )
        raise SystemExit(code)
    build_id = result.build.get("id") if isinstance(result.build, dict) else None
    _guarded = _Guarded(os.getpid(), result.revalidator, build_id, celery)


def guard(
    *,
    celery: bool = False,
    on_failure: OnFailure | None = None,
    manifest_dir: Path | str | None = None,
    config_path: Path | str | None = None,
    config: RuntimeConfig | None = None,
    http: httpx.Client | None = None,
) -> None:
    """
    Validate this process's build once (see the module docstring); raise ``SystemExit(code)``
    when it is refused. ``celery=True`` marks a Celery worker (log lines only). ``manifest_dir``
    and ``config_path`` default to ``/app/lokstep`` and ``/app/lokstep.toml``. ``config`` replaces
    the whole ``RuntimeConfig`` and ``http`` the HTTP client (tests).
    """
    if _testing.validation_disabled():
        return
    with _lock:
        if _continue_locked():
            return
        _validate_locked(
            celery=celery,
            on_failure=on_failure,
            config=config,
            manifest_dir=manifest_dir,
            config_path=config_path,
            http=http,
        )


def post_fork(server: Any, worker: Any) -> None:
    """gunicorn ``post_fork``: the worker runs its own revalidator (or validates, unguarded)."""
    guard()


def celery_worker_init(**kwargs: Any) -> None:
    """For ``celery.signals.worker_init.connect(celery_worker_init)``."""
    guard(celery=True)


def celery_worker_process_init(**kwargs: Any) -> None:
    """For ``celery.signals.worker_process_init.connect(...)`` (prefork pool children)."""
    guard(celery=True)


def _after_fork_in_child() -> None:
    """``os.register_at_fork`` handler: the child continues the parent's validation."""
    global _lock
    _lock = threading.RLock()  # another thread may have held the parent's at the fork
    try:
        if _guarded is not None and not _testing.validation_disabled():
            _continue_locked()
    except Exception as error:  # never break the fork itself; post_fork/guard() retry
        logger.error(
            "lokstep-runtime could not start the revalidator after fork (%s)",
            type(error).__name__,
        )


os.register_at_fork(after_in_child=_after_fork_in_child)


# --- test support --------------------------------------------------------------------------


def _active_revalidator() -> Revalidator | None:
    return _guarded.revalidator if _guarded is not None else None


def _pretend_forked_for_tests() -> None:
    """Make the record look inherited from a parent process (no real fork)."""
    if _guarded is not None:
        _guarded.pid = -1


def _reset_for_tests() -> None:
    global _guarded
    record, _guarded = _guarded, None
    if record is not None and record.revalidator is not None:
        record.revalidator.stop()
