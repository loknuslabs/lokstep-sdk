"""Periodic license revalidation (Task 16, design D14 and §10). No test sleeps for real."""

from __future__ import annotations

import json
import logging
import signal
import threading
from datetime import datetime, timedelta

import httpx
import pytest
from helpers import DEFAULT_APP_ID, DEFAULT_BASE_URL, DEFAULT_BUILD_ID, DEFAULT_ISSUED_AT, Root

from lokstep_runtime import ErrorCode, ValidationFailure, _state
from lokstep_runtime.installation import FileInstallationStore
from lokstep_runtime.licensing import LicenseClient, validate_with_grace
from lokstep_runtime.licensing import revalidator as revalidator_module
from lokstep_runtime.licensing.revalidator import (
    MAX_BACKOFF_SECONDS,
    MAX_INTERVAL_SECONDS,
    MIN_INTERVAL_SECONDS,
    Revalidator,
    default_on_failure,
)
from lokstep_runtime.manifest.canonical import canonicalize

PATH = "/api/v1/runtime/license/validate/"
KEY = "6f0c3c2e-1b7a-4f0e-9d1e-2b8f6a1caf3e"
SHA = "ab" * 32
GRACE_HOURS = 72
T0 = DEFAULT_ISSUED_AT + timedelta(minutes=1)


def stamp(moment: datetime) -> str:
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


class Clock:
    def __init__(self, moment: datetime):
        self.moment = moment

    def __call__(self) -> datetime:
        return self.moment


class Server:
    """A stand-in LokSTEP whose answers are stamped with the fake clock."""

    def __init__(self, app_key, clock: Clock, *, revalidate_hours: float = 24):
        self.app_key = app_key
        self.clock = clock
        self.mode = "ok"
        self.revalidate_hours = revalidate_hours
        self.bodies: list[dict] = []

    def handler(self, request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        self.bodies.append(body)
        if self.mode == "down":
            raise httpx.ConnectError("connection refused", request=request)
        now = self.clock.moment.replace(microsecond=0)
        payload = {
            "app_id": DEFAULT_APP_ID,
            "build_id": body["build_id"],
            "installation_id": body["installation_id"],
            "nonce": body["nonce"],
            "issued_at": stamp(now),
        }
        if self.mode == "ok":
            payload.update(
                valid=True,
                revalidate_after=stamp(now + timedelta(hours=self.revalidate_hours)),
                license_expires_at=None,
            )
            status = 200
        else:
            payload.update(valid=False, error=self.mode)
            status = 403
        canonical = canonicalize(payload)
        return httpx.Response(
            status, json={"payload": json.loads(canonical), **self.app_key.envelope(canonical)}
        )


class Harness:
    def __init__(self, tmp_path):
        self.root = Root()
        self.app_key = self.root.certify(app_id=DEFAULT_APP_ID)
        self.clock = Clock(T0)
        self.server = Server(self.app_key, self.clock)
        http = httpx.Client(transport=httpx.MockTransport(self.server.handler))
        self.client = LicenseClient(
            DEFAULT_BASE_URL, PATH, self.root.keyring(), DEFAULT_APP_ID, http
        )
        self.store = FileInstallationStore(tmp_path / "state")
        self.failures: list[ValidationFailure] = []
        self.delays: list[float] = []
        self.startup = validate_with_grace(
            self.client,
            self.store,
            license_key=KEY,
            build_id=DEFAULT_BUILD_ID,
            manifest_sha256=SHA,
            grace_hours=GRACE_HOURS,
            now=self.clock,
        )
        assert self.startup.valid and not self.startup.unreachable

    def sleep(self, seconds: float) -> None:
        self.delays.append(seconds)
        self.clock.moment += timedelta(seconds=seconds)

    def revalidator(self, *, on_failure=None, grace_hours=GRACE_HOURS, **changes) -> Revalidator:
        values = dict(
            license_key=KEY,
            build_id=DEFAULT_BUILD_ID,
            manifest_sha256=SHA,
            now=self.clock,
            sleep=self.sleep,
            jitter=lambda: 1.0,
        )
        values.update(changes)
        return Revalidator(
            self.client,
            self.store,
            self.startup,
            grace_hours,
            on_failure or self.failures.append,
            **values,
        )


@pytest.fixture
def harness(tmp_path) -> Harness:
    return Harness(tmp_path)


@pytest.fixture(autouse=True)
def fresh_process(monkeypatch):
    monkeypatch.setattr(_state, "_validated", True)


# --- scheduling --------------------------------------------------------------------------------


def test_first_check_waits_for_revalidate_after(harness: Harness):
    reval = harness.revalidator()
    expected = (harness.startup.revalidate_after - T0).total_seconds()
    assert reval.initial_delay() == pytest.approx(expected)
    assert expected == 24 * 3600  # issued at T0, revalidate 24 h later


@pytest.mark.parametrize(
    ("hours", "expected"),
    [(-5, MIN_INTERVAL_SECONDS), (0.001, MIN_INTERVAL_SECONDS), (24 * 7, MAX_INTERVAL_SECONDS)],
)
def test_interval_is_clamped(harness: Harness, hours, expected):
    harness.server.revalidate_hours = hours
    reval = harness.revalidator()
    assert reval.check() == expected
    assert MIN_INTERVAL_SECONDS == 60 and MAX_INTERVAL_SECONDS == 24 * 3600


def test_successful_check_reschedules_and_stores(harness: Harness):
    reval = harness.revalidator()
    harness.clock.moment += timedelta(hours=24)
    delay = reval.check()
    assert delay == pytest.approx(24 * 3600)
    stored = harness.store.load_last_envelope()
    assert stored.received_at == harness.clock.moment
    assert harness.failures == []


# --- definitive failure ------------------------------------------------------------------------


@pytest.mark.parametrize("code", ["LICENSE_REVOKED", "BUILD_REVOKED", "LICENSE_INVALID"])
def test_definitive_failure_calls_on_failure_once(harness: Harness, code):
    harness.server.mode = code
    reval = harness.revalidator()
    reval.run()
    assert [failure.code for failure in harness.failures] == [ErrorCode(code)]
    assert len(harness.delays) == 1  # slept until revalidate_after, checked once, stopped
    assert reval.failed is True
    assert reval.check() is None
    reval.run()
    assert len(harness.failures) == 1
    assert harness.store.load_last_envelope() is None
    assert _state.is_validated() is False


# --- unreachable and grace ---------------------------------------------------------------------


def test_unreachable_past_grace_calls_on_failure(harness: Harness):
    harness.server.mode = "down"
    reval = harness.revalidator()
    reval.run()
    assert [failure.code for failure in harness.failures] == [ErrorCode.LICENSE_GRACE_EXPIRED]
    grace_end = harness.startup.issued_at + timedelta(hours=GRACE_HOURS)
    assert harness.clock.moment > grace_end
    assert harness.clock.moment <= grace_end + timedelta(seconds=MAX_BACKOFF_SECONDS)
    retries = harness.delays[1:]
    assert len(retries) > 5
    assert retries[0] == MIN_INTERVAL_SECONDS
    assert max(retries) <= MAX_BACKOFF_SECONDS
    assert retries[:4] == sorted(retries[:4])  # backs off


def test_backoff_has_jitter(harness: Harness):
    harness.server.mode = "down"
    values = iter([0.0, 0.5, 1.0, 0.0])
    reval = harness.revalidator(jitter=lambda: next(values))
    harness.clock.moment += timedelta(hours=24)
    delays = [reval.check() for _ in range(4)]
    assert delays[0] == MIN_INTERVAL_SECONDS  # never sooner than the minimum
    assert delays[1] == pytest.approx(120 * 0.75)
    assert delays[2] == pytest.approx(240)
    assert delays[3] == pytest.approx(MIN_INTERVAL_SECONDS * 8 * 0.5)


def test_recovery_within_grace_resets_the_state(harness: Harness):
    harness.server.mode = "down"
    reval = harness.revalidator()
    harness.clock.moment += timedelta(hours=30)
    first = [reval.check() for _ in range(4)]
    assert first[0] < first[-1]
    harness.server.mode = "ok"
    after = reval.check()
    assert after == pytest.approx(24 * 3600)
    harness.server.mode = "down"
    assert reval.check() == MIN_INTERVAL_SECONDS  # the backoff starts over
    # The grace window now runs from the recovery, not from startup.
    harness.clock.moment += timedelta(hours=GRACE_HOURS - 1)
    assert reval.check() is not None
    assert harness.failures == []


def test_recovery_in_a_full_run(harness: Harness):
    harness.server.mode = "down"
    reval = harness.revalidator()
    real_sleep = harness.sleep

    def sleep(seconds):
        real_sleep(seconds)
        if len(harness.delays) == 6:
            harness.server.mode = "ok"
        if len(harness.delays) == 8:
            reval.stop()

    reval._sleep = sleep
    reval.run()
    assert harness.failures == []
    assert harness.delays[6] == pytest.approx(24 * 3600)


def test_store_hiccups_do_not_end_grace(harness: Harness, monkeypatch):
    reval = harness.revalidator()

    def broken(*args, **kwargs):
        raise OSError("disk gone")

    monkeypatch.setattr(harness.store, "load_last_envelope", broken)
    monkeypatch.setattr(harness.store, "get_or_create_installation_id", broken)
    harness.server.mode = "down"
    harness.clock.moment += timedelta(hours=30)
    assert reval.check() is not None
    assert harness.failures == []
    harness.server.mode = "ok"
    assert reval.check() == pytest.approx(24 * 3600)
    sent = harness.server.bodies[-1]["installation_id"]
    assert sent == harness.server.bodies[0]["installation_id"]


def test_dev_mode_revalidation_has_no_grace(tmp_path):
    harness = Harness(tmp_path)
    harness.server.mode = "down"
    # Dev mode (no build) never falls back, whatever grace_hours says.
    reval = harness.revalidator(build_id=None, manifest_sha256=None)
    reval.check()
    assert [failure.code for failure in harness.failures] == [ErrorCode.LICENSE_GRACE_EXPIRED]


# --- the thread --------------------------------------------------------------------------------


def test_thread_is_a_named_daemon_and_stop_is_idempotent(harness: Harness):
    reval = harness.revalidator(sleep=None)  # the real, interruptible wait
    reval.start()
    assert reval.running is True
    assert reval._thread.daemon is True
    assert "lokstep" in reval._thread.name
    reval.stop()
    reval.stop()
    assert reval.running is False
    assert harness.failures == []


def test_stop_before_start_is_fine(harness: Harness):
    reval = harness.revalidator()
    reval.stop()
    reval.stop()
    reval.start()  # a stopped revalidator does not start again
    assert reval.running is False


def test_thread_never_raises_into_the_interpreter(harness: Harness, monkeypatch, caplog):
    hooked = []
    monkeypatch.setattr(threading, "excepthook", lambda args: hooked.append(args))
    harness.server.mode = "LICENSE_REVOKED"

    def explode(failure):
        raise RuntimeError("on_failure blew up")

    reval = harness.revalidator(on_failure=explode, sleep=lambda seconds: None)
    reval.start()
    reval._thread.join(5)
    assert reval.running is False
    assert hooked == []
    assert "RuntimeError" in caplog.text


def test_unexpected_errors_in_a_check_are_retried(harness: Harness, monkeypatch):
    reval = harness.revalidator()

    def broken(*args, **kwargs):
        raise TypeError("bug")

    monkeypatch.setattr(revalidator_module, "validate_with_grace", broken)
    delay = reval.check()
    assert delay == MIN_INTERVAL_SECONDS
    assert harness.failures == []


def test_the_license_key_is_never_logged(harness: Harness, caplog):
    caplog.set_level(logging.DEBUG, logger="lokstep_runtime")
    harness.server.mode = "LICENSE_REVOKED"
    harness.revalidator().run()
    assert harness.failures
    assert KEY not in caplog.text


# --- the default failure handler ---------------------------------------------------------------


def test_default_on_failure_logs_and_sends_sigterm(monkeypatch, caplog):
    sent = []
    monkeypatch.setattr(revalidator_module.os, "kill", lambda pid, sig: sent.append((pid, sig)))
    monkeypatch.setattr(revalidator_module.os, "getpid", lambda: 4242)
    default_on_failure(ValidationFailure(ErrorCode.LICENSE_REVOKED, "revoked"))
    assert sent == [(4242, signal.SIGTERM)]
    critical = [r for r in caplog.records if r.levelno == logging.CRITICAL]
    assert critical and "LICENSE_REVOKED" in critical[0].getMessage()


def test_default_is_used_when_no_handler_is_given(harness: Harness, monkeypatch):
    sent = []
    monkeypatch.setattr(revalidator_module.os, "kill", lambda pid, sig: sent.append(sig))
    harness.server.mode = "LICENSE_REVOKED"
    reval = Revalidator(
        harness.client,
        harness.store,
        harness.startup,
        GRACE_HOURS,
        license_key=KEY,
        build_id=DEFAULT_BUILD_ID,
        manifest_sha256=SHA,
        now=harness.clock,
        sleep=harness.sleep,
    )
    reval.run()
    assert sent == [signal.SIGTERM]


# --- fix round 1 -------------------------------------------------------------------------------


def test_m2_a_crash_outside_check_fails_closed(harness: Harness):
    def broken_sleep(seconds):
        raise RuntimeError("sleep blew up")

    reval = harness.revalidator(sleep=broken_sleep)
    reval.run()
    assert [failure.code for failure in harness.failures] == [ErrorCode.INTERNAL_ERROR]
    assert _state.is_validated() is False
    assert reval.failed is True


def test_m2_a_crash_in_the_thread_fails_closed(harness: Harness, monkeypatch):
    hooked = []
    monkeypatch.setattr(threading, "excepthook", lambda args: hooked.append(args))

    def broken_sleep(seconds):
        raise RuntimeError("sleep blew up")

    reval = harness.revalidator(sleep=broken_sleep).start()
    reval._thread.join(5)
    assert [failure.code for failure in harness.failures] == [ErrorCode.INTERNAL_ERROR]
    assert hooked == [] and _state.is_validated() is False


def test_m3_a_grace_startup_keeps_its_envelope_in_memory(harness: Harness, monkeypatch):
    harness.server.mode = "down"
    harness.clock.moment = T0 + timedelta(hours=2)
    startup = validate_with_grace(
        harness.client,
        harness.store,
        license_key=KEY,
        build_id=DEFAULT_BUILD_ID,
        manifest_sha256=SHA,
        grace_hours=GRACE_HOURS,
        now=harness.clock,
    )
    assert startup.valid and startup.unreachable
    harness.startup = startup
    reval = harness.revalidator()

    def broken(*args, **kwargs):
        raise OSError("store gone")

    monkeypatch.setattr(harness.store, "load_last_envelope", broken)
    harness.clock.moment = T0 + timedelta(hours=60)
    assert reval.check() is not None
    assert harness.failures == []
    # The remembered envelope gives the same grace end as the stored one: no extension either.
    harness.clock.moment = startup.grace_until + timedelta(seconds=2)
    assert reval.check() is None
    assert [failure.code for failure in harness.failures] == [ErrorCode.LICENSE_GRACE_EXPIRED]
