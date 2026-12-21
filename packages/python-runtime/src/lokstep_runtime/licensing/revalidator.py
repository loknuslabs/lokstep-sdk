"""Periodic license revalidation (design D14, D18 and §10).

A ``Revalidator`` runs on a daemon thread in a long-running process (``guard()``, Task 17). It
revalidates when the last signed answer's ``revalidate_after`` comes (clamped to between 60 s and
24 h from now) with the same ``validate_with_grace`` the startup uses, so its rules are the startup
rules:

- **Online success**: the new envelope is stored and the next check is scheduled from its
  ``revalidate_after``. Any backoff is reset.
- **A definitive failure** (a verified signed refusal, or LokSTEP's unsigned LICENSE_INVALID):
  ``on_failure`` is called once and the thread ends.
- **Unreachable**: while the stored last success is within ``grace_hours``, retry with exponential
  backoff (60 s doubling to at most 1 h, with jitter), never sleeping past the end of the grace
  period. Once it ends, ``validate_with_grace`` refuses with ``LICENSE_GRACE_EXPIRED`` and
  ``on_failure`` is called. Dev mode (``build_id=None``) has no grace.

The installation ID is pinned to the one validated at startup, and the last good envelope is also
kept in memory, so a store hiccup (a database restart) during an outage does not end the grace
period early.

The default ``on_failure`` logs at CRITICAL and sends ``SIGTERM`` to this process: the clean
shutdown signal gunicorn, Celery and most process managers handle (a gunicorn worker stops
gracefully; its replacement runs ``guard()`` again at boot and is refused). Task 17's ``guard()``
may pass its own handler, for example to stop the gunicorn arbiter.

The thread never raises into the interpreter: every error is logged, unexpected ones are retried
within the grace period like an outage.
"""

from __future__ import annotations

import logging
import os
import random
import signal
import threading
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from typing import Any

from lokstep_runtime import _state
from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.installation.store import (
    InstallationStore,
    StoredEnvelope,
    valid_installation_id,
)
from lokstep_runtime.licensing.client import (
    CLOCK_SKEW,
    LicenseClient,
    LicenseResult,
    utc_now,
    validate_with_grace,
)
from lokstep_runtime.licensing.envelope import mask_license_key

__all__ = [
    "MAX_BACKOFF_SECONDS",
    "MAX_INTERVAL_SECONDS",
    "MIN_INTERVAL_SECONDS",
    "Revalidator",
    "default_on_failure",
]

logger = logging.getLogger("lokstep_runtime")

MIN_INTERVAL_SECONDS = 60.0
MAX_INTERVAL_SECONDS = 24 * 3600.0
MAX_BACKOFF_SECONDS = 3600.0


def default_on_failure(failure: ValidationFailure) -> None:
    """Log at CRITICAL, then ``SIGTERM`` this process (a clean shutdown)."""
    logger.critical(
        "lokstep-runtime license revalidation failed: %s: %s; stopping this process (SIGTERM)",
        failure.code.value,
        failure.detail,
    )
    os.kill(os.getpid(), signal.SIGTERM)


def _aware_utc(moment: Any) -> datetime:
    if not isinstance(moment, datetime) or moment.utcoffset() is None:
        raise TypeError("now() must return a timezone-aware datetime")
    return moment.astimezone(UTC)


class _RevalidationStore:
    """
    The deployment's store, with the installation ID pinned and the last good envelope also kept
    in memory. ``load_last_envelope`` returns the newer of the stored and the remembered envelope,
    so a store that fails during an outage cannot end the grace period early.
    """

    def __init__(self, store: InstallationStore, installation_id: str | None):
        self._store = store
        self._installation_id = installation_id
        self._remembered: StoredEnvelope | None = None

    def get_or_create_installation_id(self) -> str:
        if self._installation_id is None:
            installation_id = self._store.get_or_create_installation_id()
            if valid_installation_id(installation_id):
                self._installation_id = installation_id
            return installation_id
        return self._installation_id

    def remember(self, envelope: StoredEnvelope) -> None:
        self._remembered = envelope

    def load_last_envelope(self) -> StoredEnvelope | None:
        try:
            stored = self._store.load_last_envelope()
        except Exception as error:
            logger.warning(
                "lokstep-runtime cannot load the stored license response (%s); using the one "
                "this process validated",
                type(error).__name__,
            )
            stored = None
        candidates = [
            envelope
            for envelope in (stored, self._remembered)
            if isinstance(envelope, StoredEnvelope)
        ]
        if not candidates:
            return None
        return max(candidates, key=lambda envelope: envelope.received_at)

    def save_envelope(self, env: StoredEnvelope) -> None:
        self._remembered = env
        self._store.save_envelope(env)

    def clear_envelope(self) -> None:
        self._remembered = None
        self._store.clear_envelope()


class Revalidator:
    """
    Revalidates the license on a daemon thread (rules in the module docstring).

    ``client``, ``store``, ``license_key``, ``build_id`` and ``manifest_sha256`` are what startup
    validated with (``build_id=None`` and ``manifest_sha256=None`` in dev mode). ``interval_source``
    is the startup's accepted ``LicenseResult``: its ``revalidate_after`` schedules the first check
    (a datetime is accepted too, and None means "in 24 h"); every later check schedules the next.
    ``on_failure`` (default ``default_on_failure``) is called at most once, from the thread.

    ``now``, ``sleep`` and ``jitter`` are for tests: ``sleep(seconds)`` replaces the default
    interruptible wait (``stop()`` still ends the loop after it returns) and ``jitter()`` returns a
    float in [0, 1].
    """

    def __init__(
        self,
        client: LicenseClient,
        store: InstallationStore,
        interval_source: LicenseResult | datetime | None,
        grace_hours: int,
        on_failure: Callable[[ValidationFailure], None] | None = None,
        *,
        license_key: str,
        build_id: str | None,
        manifest_sha256: str | None,
        installation_id: str | None = None,
        now: Callable[[], datetime] = utc_now,
        sleep: Callable[[float], Any] | None = None,
        jitter: Callable[[], float] = random.random,
    ):
        self._client = client
        self._grace_hours = grace_hours
        self._on_failure = on_failure or default_on_failure
        self._license_key = license_key
        self._build_id = build_id
        self._manifest_sha256 = manifest_sha256
        self._now = now
        self._stopped = threading.Event()
        self._sleep_override = sleep
        self._sleep = sleep or self._stopped.wait
        self._jitter = jitter
        self._thread: threading.Thread | None = None
        self._attempts = 0
        self._failed = False
        self._lock = threading.Lock()

        startup = interval_source if isinstance(interval_source, LicenseResult) else None
        if installation_id is None and startup is not None:
            payload = (
                startup.envelope.get("payload") if isinstance(startup.envelope, dict) else None
            )
            candidate = payload.get("installation_id") if isinstance(payload, dict) else None
            installation_id = candidate if valid_installation_id(candidate) else None
        self._store = _RevalidationStore(store, installation_id)

        current = self._utc_now()
        if startup is not None:
            self._next_at = startup.revalidate_after
            if startup.unreachable and startup.grace_until is not None:
                self._last_ok_at = startup.grace_until - timedelta(hours=grace_hours)
            else:
                self._last_ok_at = current
            remembered = self._startup_envelope(startup, build_id, installation_id, current)
            if remembered is not None:
                self._store.remember(remembered)
            # A startup that ran on the stored answer retries on the backoff schedule.
            self._startup_unreachable = startup.unreachable
        else:
            self._next_at = interval_source if isinstance(interval_source, datetime) else None
            self._last_ok_at = current
            self._startup_unreachable = False

    def _startup_envelope(
        self,
        startup: LicenseResult,
        build_id: str | None,
        installation_id: str | None,
        current: datetime,
    ) -> StoredEnvelope | None:
        """
        The envelope startup accepted, to keep in memory. After an online success it was received
        just now; after a grace fallback it is the stored one, with the received time that yields
        the same ``grace_until`` (``min(received_at, issued_at + skew) + grace``), so a store
        outage during the same LokSTEP outage cannot shorten grace.
        """
        if not startup.valid or installation_id is None or startup.issued_at is None:
            return None
        if startup.unreachable:
            if startup.grace_until is None:
                return None
            received_at = startup.grace_until - timedelta(hours=self._grace_hours)
        else:
            received_at = min(current, startup.issued_at + CLOCK_SKEW)
        try:
            return StoredEnvelope(
                raw=startup.envelope,
                build_id=build_id,
                installation_id=installation_id,
                issued_at=startup.issued_at,
                received_at=received_at,
            )
        except (TypeError, ValueError, OverflowError):
            return None

    # --- state -----------------------------------------------------------------------------------

    @property
    def running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    @property
    def failed(self) -> bool:
        return self._failed

    def _utc_now(self) -> datetime:
        return _aware_utc(self._now())

    # --- scheduling ------------------------------------------------------------------------------

    def _until(self, moment: datetime | None) -> float:
        """Seconds until ``moment``, clamped to [60 s, 24 h]; 24 h when there is none."""
        if moment is None:
            return MAX_INTERVAL_SECONDS
        seconds = (moment - self._utc_now()).total_seconds()
        return min(MAX_INTERVAL_SECONDS, max(MIN_INTERVAL_SECONDS, seconds))

    def _backoff(self, grace_until: datetime | None) -> float:
        self._attempts += 1
        base = min(MAX_BACKOFF_SECONDS, MIN_INTERVAL_SECONDS * 2 ** min(self._attempts - 1, 32))
        jitter = min(1.0, max(0.0, float(self._jitter())))
        delay = max(MIN_INTERVAL_SECONDS, base * (0.5 + 0.5 * jitter))
        if grace_until is not None:
            # Look again right after the grace period ends rather than sleeping past it.
            remaining = (grace_until - self._utc_now()).total_seconds() + 1.0
            delay = min(delay, max(1.0, remaining))
        return delay

    def initial_delay(self) -> float:
        """Seconds until the first check."""
        if self._startup_unreachable:
            return self._backoff(None)
        return self._until(self._next_at)

    # --- one check -------------------------------------------------------------------------------

    def _fail(self, failure: ValidationFailure) -> None:
        with self._lock:
            if self._failed:
                return
            self._failed = True
        _state.set_validated(False)
        self._stopped.set()
        detail = failure.detail
        if self._license_key and self._license_key in detail:
            failure = ValidationFailure(
                failure.code, detail.replace(self._license_key, mask_license_key(self._license_key))
            )
        try:
            self._on_failure(failure)
        except Exception as error:
            logger.error(
                "lokstep-runtime revalidation failure handler raised %s", type(error).__name__
            )

    def check(self) -> float | None:
        """
        Revalidate once. Returns the seconds until the next check, or None once ``on_failure`` was
        called (now or earlier). Never raises.
        """
        if self._failed:
            return None
        try:
            result = validate_with_grace(
                self._client,
                self._store,
                license_key=self._license_key,
                build_id=self._build_id,
                manifest_sha256=self._manifest_sha256,
                grace_hours=self._grace_hours,
                now=self._now,
            )
        except ValidationFailure as failure:
            self._fail(failure)
            return None
        except Exception as error:
            return self._unexpected(error)

        if result.unreachable:
            return self._backoff(result.grace_until)
        self._attempts = 0
        self._last_ok_at = self._utc_now()
        self._next_at = result.revalidate_after
        logger.info("lokstep-runtime license revalidated")
        return self._until(result.revalidate_after)

    def _unexpected(self, error: Exception) -> float | None:
        """A bug, not an answer: retry like an outage, but never past the grace period."""
        try:
            deadline = self._last_ok_at + timedelta(hours=self._grace_hours)
            expired = self._utc_now() > deadline
        except Exception:
            deadline, expired = None, True
        logger.error(
            "lokstep-runtime license revalidation failed unexpectedly (%s)", type(error).__name__
        )
        if expired:
            self._fail(
                ValidationFailure(
                    ErrorCode.INTERNAL_ERROR,
                    f"license revalidation kept failing unexpectedly ({type(error).__name__}) "
                    "past the grace period",
                )
            )
            return None
        return self._backoff(deadline)

    # --- the loop --------------------------------------------------------------------------------

    def run(self) -> None:
        """Run the loop in the calling thread until ``stop()`` or a failure. Never raises."""
        try:
            delay: float | None = self.initial_delay()
            while delay is not None and not self._stopped.is_set():
                self._sleep(delay)
                if self._stopped.is_set():
                    break
                delay = self.check()
        except BaseException as error:  # the thread must never raise into the interpreter
            logger.error("lokstep-runtime revalidator stopped (%s)", type(error).__name__)
            # Fail closed: a revalidator that is not running must not leave the process validated.
            try:
                self._fail(
                    ValidationFailure(
                        ErrorCode.INTERNAL_ERROR,
                        f"license revalidation stopped unexpectedly ({type(error).__name__})",
                    )
                )
            except BaseException:  # pragma: no cover - on_failure raising BaseException
                pass

    def for_child_process(self) -> Revalidator:
        """
        A fresh, unstarted revalidator for a forked child (gunicorn ``--preload``, Celery
        prefork): the same client, store, pinned installation ID, remembered envelope, grace
        window and schedule, with its own thread, stop event and lock. A thread does not survive
        ``fork()``, so this process's revalidator never runs in the child; nothing of its thread
        state (a lock another thread may have held at the fork) is shared. The parent's state is
        only read, never locked. A failed revalidator has nothing to hand on: ``RuntimeError``.
        """
        if self._failed:
            raise RuntimeError("a failed revalidator cannot be continued in a child process")
        child = Revalidator.__new__(Revalidator)
        child.__dict__.update(self.__dict__)
        child._stopped = threading.Event()
        child._sleep = self._sleep_override or child._stopped.wait
        child._thread = None
        child._lock = threading.Lock()
        child._failed = False
        store = _RevalidationStore(self._store._store, self._store._installation_id)
        store._remembered = self._store._remembered
        child._store = store
        return child

    def start(self) -> Revalidator:
        """Start the daemon thread (once; a stopped revalidator does not start again)."""
        with self._lock:
            if self._thread is not None or self._stopped.is_set():
                return self
            self._thread = threading.Thread(
                target=self.run, name="lokstep-license-revalidator", daemon=True
            )
            self._thread.start()
        return self

    def stop(self, timeout: float | None = 5.0) -> None:
        """Stop the loop (idempotent) and wait up to ``timeout`` seconds for the thread."""
        self._stopped.set()
        thread = self._thread
        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout)
