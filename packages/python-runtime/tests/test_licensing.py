"""License client, installation store, dev mode and startup grace (Task 15).

Design D11, D13, D14, D18 and §7.2.

A stand-in LokSTEP behind ``httpx.MockTransport`` answers exactly as
``lokstep-services/catalog/services/runtime_license_service.py`` does: a signed envelope
``{"payload": {...}, schema_version, kid, alg, signature, certificate, certificate_signature}``
for success and every signed failure, an unsigned ``LICENSE_INVALID`` when no build is known, and an
unsigned 400 ``validation_error`` for a malformed request.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import stat
import subprocess
import sys
import threading
from datetime import UTC, datetime, timedelta
from pathlib import Path

import httpx
import pytest
from helpers import (
    DEFAULT_APP_ID,
    DEFAULT_BASE_URL,
    DEFAULT_BUILD_ID,
    DEFAULT_ISSUED_AT,
    Root,
    runtime_manifest,
    timestamp,
    write_manifests,
)

from lokstep_runtime import ErrorCode, ValidationFailure, _testing
from lokstep_runtime.installation import (
    FileInstallationStore,
    InstallationStore,
    StoredEnvelope,
)
from lokstep_runtime.licensing import (
    CLOCK_SKEW,
    DEV_MODE_LICENSE_PATH,
    MAX_RESPONSE_BYTES,
    PRODUCTION_API_ORIGIN,
    REQUEST_TIMEOUT_SECONDS,
    LicenseClient,
    LicenseResult,
    dev_mode_client,
    dev_mode_enabled,
    mask_license_key,
    validate_with_grace,
)
from lokstep_runtime.manifest.canonical import canonicalize
from lokstep_runtime.manifest.keyring import PRODUCTION_KEYRING, origin_of
from lokstep_runtime.manifest.loader import load_runtime_manifest

PATH = "/api/v1/runtime/license/validate/"
URL = DEFAULT_BASE_URL + PATH
KEY = "6f0c3c2e-1b7a-4f0e-9d1e-2b8f6a1caf3e"
SHA = hashlib.sha256(b"runtime-manifest.json bytes").hexdigest()
INSTALLATION = "3f7d9c1a-0b2e-4c55-9a77-1e2d3c4b5a69"
OTHER_BUILD_ID = "11111111-2222-4333-8444-555555555555"
OTHER_APP_ID = "00000000-0000-4000-8000-000000000000"
ISSUED = DEFAULT_ISSUED_AT
NONCE_RE = re.compile(r"\A[A-Za-z0-9_-]{16,128}\Z")

DEFINITIVE = [
    ("LICENSE_INVALID", 403),
    ("LICENSE_REVOKED", 403),
    ("BUILD_IDENTITY_INVALID", 400),
    ("BUILD_REVOKED", 403),
    ("ACTIVATION_LIMIT_REACHED", 403),
    ("DEV_MODE_LICENSE_REQUIRED", 403),
]


# --- a stand-in LokSTEP ------------------------------------------------------------------------


def signed(app_key, payload: dict) -> dict:
    """``runtime_license_service._sign``: the payload decoded from exactly the signed bytes."""
    canonical = canonicalize(payload)
    return {"payload": json.loads(canonical), **app_key.envelope(canonical)}


def success_payload(body: dict, *, issued_at: datetime = ISSUED, **changes) -> dict:
    payload = {
        "valid": True,
        "app_id": DEFAULT_APP_ID,
        "build_id": body["build_id"],
        "installation_id": body["installation_id"],
        "nonce": body["nonce"],
        "issued_at": timestamp(issued_at),
        "revalidate_after": timestamp(issued_at + timedelta(hours=24)),
        "license_expires_at": None,
    }
    payload.update(changes)
    return payload


def failure_payload(body: dict, code: str, *, issued_at: datetime = ISSUED, **changes) -> dict:
    payload = {
        "valid": False,
        "error": code,
        "app_id": DEFAULT_APP_ID,
        "build_id": body["build_id"],
        "installation_id": body["installation_id"],
        "nonce": body["nonce"],
        "issued_at": timestamp(issued_at),
    }
    payload.update(changes)
    return payload


class Server:
    """``answer(body)`` returns ``(status, json)``, an ``httpx.Response``, or raises."""

    def __init__(self, answer):
        self.answer = answer
        self.requests: list[tuple[httpx.Request, dict]] = []

    def handler(self, request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        self.requests.append((request, body))
        result = self.answer(body, request)
        if isinstance(result, httpx.Response):
            return result
        status, document = result
        return httpx.Response(status, json=document)


@pytest.fixture
def root():
    return Root()


@pytest.fixture
def app_key(root):
    return root.certify(app_id=DEFAULT_APP_ID)


@pytest.fixture
def ok_server(app_key):
    return Server(lambda body, request: (200, signed(app_key, success_payload(body))))


def make_client(root, server, *, app_id=DEFAULT_APP_ID, base_url=DEFAULT_BASE_URL, keyring=None):
    http = httpx.Client(transport=httpx.MockTransport(server.handler))
    return LicenseClient(base_url, PATH, keyring or root.keyring(), app_id, http=http)


def validate(client, **changes) -> LicenseResult:
    args = dict(
        license_key=KEY,
        installation_id=INSTALLATION,
        build_id=DEFAULT_BUILD_ID,
        manifest_sha256=SHA,
        dev_mode=False,
    )
    args.update(changes)
    return client.validate(**args)


class Clock:
    def __init__(self, moment: datetime):
        self.moment = moment

    def __call__(self) -> datetime:
        return self.moment


def grace(client, store, clock, *, grace_hours=72, build_id=DEFAULT_BUILD_ID, sha=SHA, key=KEY):
    return validate_with_grace(
        client,
        store,
        license_key=key,
        build_id=build_id,
        manifest_sha256=sha,
        grace_hours=grace_hours,
        now=clock,
    )


def unreachable(body, request):
    raise httpx.ConnectError("connection refused", request=request)


@pytest.fixture
def store(tmp_path):
    return FileInstallationStore(tmp_path / "state")


@pytest.fixture
def primed(root, ok_server, store):
    """A store holding a good envelope, received one minute after it was issued."""
    client = make_client(root, ok_server)
    result = grace(client, store, Clock(ISSUED + timedelta(minutes=1)))
    assert result.valid and not result.unreachable
    ok_server.answer = unreachable
    return client


# --- online validation -------------------------------------------------------------------------


def test_valid_response(root, ok_server):
    result = validate(make_client(root, ok_server))
    assert result.valid is True
    assert result.code is None
    assert result.unreachable is False
    assert result.issued_at == ISSUED
    assert result.revalidate_after == ISSUED + timedelta(hours=24)
    assert result.license_expires_at is None
    assert result.envelope["payload"]["valid"] is True
    assert set(result.envelope) == {
        "payload",
        "schema_version",
        "kid",
        "alg",
        "signature",
        "certificate",
        "certificate_signature",
    }


def test_request_shape(root, ok_server):
    client = make_client(root, ok_server)
    validate(client)
    validate(client)
    (first, body), (_, second) = ok_server.requests
    assert first.method == "POST"
    assert str(first.url) == URL
    assert first.headers["content-type"] == "application/json"
    assert body == {
        "license_key": KEY,
        "installation_id": INSTALLATION,
        "build_id": DEFAULT_BUILD_ID,
        "runtime_manifest_sha256": SHA,
        "nonce": body["nonce"],
        "dev_mode": False,
    }
    assert NONCE_RE.fullmatch(body["nonce"])
    assert body["nonce"] != second["nonce"]


def test_license_expiry_is_reported(root, app_key):
    expires = "2027-06-30T00:00:00Z"
    server = Server(
        lambda body, request: (
            200,
            signed(app_key, success_payload(body, license_expires_at=expires)),
        )
    )
    result = validate(make_client(root, server))
    assert result.valid
    assert result.license_expires_at == datetime(2027, 6, 30, tzinfo=UTC)


def test_valid_response_is_saved(root, ok_server, store):
    clock = Clock(ISSUED + timedelta(seconds=30))
    result = grace(make_client(root, ok_server), store, clock)
    assert result.valid
    saved = store.load_last_envelope()
    assert saved is not None
    assert saved.raw == result.envelope
    assert saved.build_id == DEFAULT_BUILD_ID
    assert saved.installation_id == store.get_or_create_installation_id()
    assert saved.issued_at == ISSUED
    assert saved.received_at == clock.moment
    # The installation ID sent is the store's.
    assert ok_server.requests[0][1]["installation_id"] == saved.installation_id


@pytest.mark.parametrize(("code", "status"), DEFINITIVE)
def test_definitive_codes(root, app_key, code, status):
    server = Server(lambda body, request: (status, signed(app_key, failure_payload(body, code))))
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.code is ErrorCode(code)
    assert result.unreachable is False
    assert result.issued_at == ISSUED
    assert result.envelope["payload"]["error"] == code


@pytest.mark.parametrize(("code", "status"), DEFINITIVE)
def test_definitive_codes_refuse_at_once_and_drop_the_stored_envelope(
    root, app_key, store, primed, code, status
):
    primed_envelope = store.load_last_envelope()
    assert primed_envelope is not None
    server = Server(lambda body, request: (status, signed(app_key, failure_payload(body, code))))
    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, server), store, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode(code)
    # A refusal LokSTEP signed revokes the offline fallback too.
    assert store.load_last_envelope() is None


def test_signed_failure_on_200_is_still_a_failure(root, app_key):
    server = Server(
        lambda body, request: (200, signed(app_key, failure_payload(body, "LICENSE_REVOKED")))
    )
    result = validate(make_client(root, server))
    assert result.valid is False and result.code is ErrorCode.LICENSE_REVOKED


def test_signed_valid_on_a_refusal_status_is_unreachable(root, app_key):
    server = Server(lambda body, request: (403, signed(app_key, success_payload(body))))
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True


def test_activation_limit_on_400_is_definitive_even_with_grace(root, app_key, store, primed):
    # Review Focus: a 4xx carrying a signed error code refuses at once, never starts grace.
    server = Server(
        lambda body, request: (
            400,
            signed(app_key, failure_payload(body, "ACTIVATION_LIMIT_REACHED")),
        )
    )
    client = make_client(root, server)
    result = validate(client)
    assert result.valid is False
    assert result.code is ErrorCode.ACTIVATION_LIMIT_REACHED
    assert result.unreachable is False
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode.ACTIVATION_LIMIT_REACHED


# --- unreachable -------------------------------------------------------------------------------


@pytest.mark.parametrize("status", [500, 502, 503, 504, 429, 408])
def test_server_errors_and_throttling_are_unreachable(root, status):
    server = Server(lambda body, request: httpx.Response(status, text="Service Unavailable"))
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.unreachable is True
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert str(status) in result.detail


@pytest.mark.parametrize(
    "error",
    [
        httpx.ReadTimeout,
        httpx.ConnectTimeout,
        httpx.WriteTimeout,
        httpx.PoolTimeout,
        httpx.ConnectError,
        httpx.ReadError,
        httpx.RemoteProtocolError,
        httpx.ProxyError,
    ],
)
def test_transport_errors_and_timeouts_are_unreachable(root, error):
    def answer(body, request):
        raise error("boom", request=request)

    result = validate(make_client(root, Server(answer)))
    assert result.unreachable is True
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.valid is False


def test_os_error_is_unreachable(root):
    def answer(body, request):
        raise ConnectionResetError("reset")

    result = validate(make_client(root, Server(answer)))
    assert result.unreachable is True


@pytest.mark.parametrize("status", [301, 302, 303, 307, 308])
def test_redirects_are_not_followed_and_count_as_unreachable(root, app_key, status):
    def answer(body, request):
        if request.url.path == PATH:
            return httpx.Response(
                status, headers={"Location": "https://lokstep-api.test/elsewhere"}
            )
        return 200, signed(app_key, success_payload(body))

    server = Server(answer)
    result = validate(make_client(root, server))
    assert result.unreachable is True
    assert len(server.requests) == 1


def test_default_http_client_settings(monkeypatch):
    seen = {}
    real = httpx.Client

    class Spy(real):
        def __init__(self, **kwargs):
            seen.update(kwargs)
            super().__init__(**kwargs)

    monkeypatch.setattr(httpx, "Client", Spy)
    client = LicenseClient(DEFAULT_BASE_URL, PATH, Root().keyring(), DEFAULT_APP_ID)
    # Nothing listens on lokstep-api.test; an unreachable answer is all this needs.
    monkeypatch.setattr(
        httpx.HTTPTransport,
        "handle_request",
        lambda self, request: (_ for _ in ()).throw(httpx.ConnectError("no", request=request)),
    )
    result = validate(client)
    assert result.unreachable
    assert REQUEST_TIMEOUT_SECONDS == 10.0
    assert seen["follow_redirects"] is False
    assert seen["verify"] is True
    assert seen["timeout"] == REQUEST_TIMEOUT_SECONDS


# --- invalid answers ---------------------------------------------------------------------------


def test_forged_body_is_unreachable(root, app_key):
    # Signed by a key the pinned root never certified.
    forger = Root(kid=root.kid).certify(app_id=DEFAULT_APP_ID)
    server = Server(lambda body, request: (200, signed(forger, success_payload(body))))
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True


def test_tampered_payload_is_unreachable(root, app_key):
    def answer(body, request):
        document = signed(app_key, failure_payload(body, "LICENSE_REVOKED"))
        document["payload"]["valid"] = True
        del document["payload"]["error"]
        document["payload"]["revalidate_after"] = timestamp(ISSUED + timedelta(hours=24))
        document["payload"]["license_expires_at"] = None
        return 200, document

    result = validate(make_client(root, Server(answer)))
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True


def test_unsigned_license_invalid_is_response_invalid(root):
    # The backend's only unsigned answer: LICENSE_INVALID when no known build was sent.
    server = Server(
        lambda body, request: (
            403,
            {"payload": {"valid": False, "error": "LICENSE_INVALID", "nonce": body["nonce"]}},
        )
    )
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.code is ErrorCode.LICENSE_RESPONSE_INVALID
    assert result.unreachable is False
    assert "LICENSE_INVALID" in result.detail


def test_unsigned_valid_is_unreachable(root):
    server = Server(lambda body, request: (200, {"payload": success_payload(body)}))
    result = validate(make_client(root, server))
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True


def test_validation_error_is_unreachable_with_its_details(root):
    # Ruling R30: only LokSTEP's unsigned LICENSE_INVALID body is a definitive unsigned answer.
    server = Server(
        lambda body, request: (
            400,
            {"error": "validation_error", "details": {"nonce": ["Use 16-128 URL-safe characters"]}},
        )
    )
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True
    assert "validation_error" in result.detail and "nonce" in result.detail


@pytest.mark.parametrize("status", [400, 401, 403, 404, 405, 409, 410, 418, 451])
@pytest.mark.parametrize(
    "response",
    [
        {"text": "<html><body>Access denied</body></html>"},
        {"json": {"detail": "nope"}},
        {"json": {"error": "forbidden"}},
        {"json": {"payload": {"valid": False, "error": "LICENSE_REVOKED"}}},
        {"json": []},
        {"content": b""},
    ],
    ids=["html", "drf-detail", "other-error", "unsigned-other-code", "list", "empty"],
)
def test_unsigned_non_answer_4xx_is_unreachable(root, status, response):
    # Ruling R30: a proxy, WAF or gateway answering 4xx says nothing about the license.
    server = Server(lambda body, request: httpx.Response(status, **response))
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.unreachable is True
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert str(status) in result.detail


def test_oversized_4xx_is_unreachable(root):
    server = Server(lambda body, request: httpx.Response(403, text="x" * (MAX_RESPONSE_BYTES + 1)))
    result = validate(make_client(root, server))
    assert result.unreachable is True


@pytest.mark.parametrize("status", [401, 404, 405])
def test_unsigned_license_invalid_on_any_4xx_stays_definitive(root, status):
    server = Server(
        lambda body, request: (
            status,
            {"payload": {"valid": False, "error": "LICENSE_INVALID", "nonce": body["nonce"]}},
        )
    )
    result = validate(make_client(root, server))
    assert result.code is ErrorCode.LICENSE_RESPONSE_INVALID
    assert result.unreachable is False


@pytest.mark.parametrize("status", [401, 404])
def test_signed_refusal_on_another_4xx_is_definitive(root, app_key, status):
    server = Server(
        lambda body, request: (status, signed(app_key, failure_payload(body, "LICENSE_REVOKED")))
    )
    result = validate(make_client(root, server))
    assert result.code is ErrorCode.LICENSE_REVOKED and result.unreachable is False


def test_signed_but_forged_4xx_is_unreachable(root):
    forger = Root(kid=root.kid).certify(app_id=DEFAULT_APP_ID)
    server = Server(
        lambda body, request: (403, signed(forger, failure_payload(body, "LICENSE_REVOKED")))
    )
    result = validate(make_client(root, server))
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE and result.unreachable is True


def test_non_answer_4xx_starts_grace(root, store, primed):
    primed._http = httpx.Client(
        transport=httpx.MockTransport(lambda request: httpx.Response(403, text="<html>WAF</html>"))
    )
    result = grace(primed, store, Clock(ISSUED + timedelta(hours=2)))
    assert result.valid is True and result.unreachable is True


@pytest.mark.parametrize("status", [201, 202, 204])
def test_unexpected_success_statuses_are_unreachable(root, status):
    server = Server(lambda body, request: httpx.Response(status, json={"detail": "nope"}))
    result = validate(make_client(root, server))
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True
    assert str(status) in result.detail


@pytest.mark.parametrize(
    "content",
    [
        b"",
        b"not json",
        b"[]",
        b"null",
        b'{"payload": 1}',
        b'{"payload": {}, "signature": 5}',
        b'{"payload": {"valid": true}, "payload": {"valid": false}}',
        b'{"payload": {"valid": 1.5}}',
        b"[" * 5_000,
        b"\xff\xfe",
    ],
    ids=["empty", "text", "list", "null", "int", "bad-sig", "dup", "float", "deep", "utf16"],
)
def test_garbage_bodies_are_unreachable(root, content):
    server = Server(lambda body, request: httpx.Response(200, content=content))
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True


def test_oversized_body_is_unreachable(root, app_key):
    def answer(body, request):
        document = signed(app_key, success_payload(body))
        document["padding"] = "x" * (MAX_RESPONSE_BYTES + 1)
        return 200, document

    result = validate(make_client(root, Server(answer)))
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert "large" in result.detail
    assert result.unreachable is True


def test_replayed_envelope_with_an_old_nonce_is_unreachable(root, app_key):
    old = {"build_id": DEFAULT_BUILD_ID, "installation_id": INSTALLATION, "nonce": "o" * 43}
    recorded = signed(app_key, success_payload(old))
    server = Server(lambda body, request: (200, recorded))
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert "nonce" in result.detail
    assert result.unreachable is True


@pytest.mark.parametrize(
    "changes",
    [
        {"build_id": OTHER_BUILD_ID},
        {"build_id": None},
        {"installation_id": "another-installation"},
        {"app_id": OTHER_APP_ID},
    ],
    ids=["other-build", "no-build", "other-installation", "other-app-in-payload"],
)
def test_envelope_for_another_build_installation_or_app_is_unreachable(root, app_key, changes):
    server = Server(lambda body, request: (200, signed(app_key, success_payload(body, **changes))))
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True


def test_build_id_comparison_ignores_uuid_spelling(root, app_key):
    server = Server(
        lambda body, request: (
            200,
            signed(app_key, success_payload(body, build_id=DEFAULT_BUILD_ID.lower())),
        )
    )
    result = validate(make_client(root, server), build_id=DEFAULT_BUILD_ID.upper())
    assert result.valid


def test_valid_signature_from_the_wrong_app_is_unreachable(root):
    other_app_key = root.certify(app_id=OTHER_APP_ID)
    server = Server(
        lambda body, request: (
            200,
            signed(other_app_key, success_payload(body, app_id=OTHER_APP_ID)),
        )
    )
    result = validate(make_client(root, server))
    assert result.valid is False
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert OTHER_APP_ID in result.detail
    assert result.unreachable is True


def test_signature_from_a_root_not_bound_to_this_origin_is_unreachable(app_key):
    # A staging root (bound to its own API) cannot answer for another origin.
    staging = Root(kid="root-staging", api_origins=("https://staging-api.test",))
    staging_key = staging.certify(app_id=DEFAULT_APP_ID)
    server = Server(lambda body, request: (200, signed(staging_key, success_payload(body))))
    keyring = Root().keyring(staging)
    result = validate(make_client(None, server, keyring=keyring))
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert "not bound" in result.detail
    assert result.unreachable is True


@pytest.mark.parametrize(
    "changes",
    [
        {"valid": "true"},
        {"issued_at": "2026-12-21 10:00:00"},
        {"revalidate_after": None},
        {"license_expires_at": "soon"},
        {"error": "LICENSE_INVALID"},
        {"nonce": None},
    ],
)
def test_malformed_signed_success_payloads_are_unreachable(root, app_key, changes):
    server = Server(lambda body, request: (200, signed(app_key, success_payload(body, **changes))))
    result = validate(make_client(root, server))
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True


def test_missing_revalidate_after_on_success_is_unreachable(root, app_key):
    def answer(body, request):
        payload = success_payload(body)
        del payload["revalidate_after"]
        return 200, signed(app_key, payload)

    assert validate(make_client(root, Server(answer))).code is ErrorCode.LICENSE_API_UNAVAILABLE


@pytest.mark.parametrize("error", ["LICENSE_EXPIRED", "VALID", "SOMETHING_NEW", None, 7])
def test_unknown_signed_error_codes_are_unreachable(root, app_key, error):
    server = Server(lambda body, request: (403, signed(app_key, failure_payload(body, error))))
    result = validate(make_client(root, server))
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True


def test_failure_payloads_need_no_revalidate_after_or_expiry(root, app_key):
    server = Server(
        lambda body, request: (403, signed(app_key, failure_payload(body, "LICENSE_REVOKED")))
    )
    result = validate(make_client(root, server))
    assert result.code is ErrorCode.LICENSE_REVOKED
    assert result.revalidate_after is None


# --- startup grace -----------------------------------------------------------------------------


def test_grace_inside_the_window(root, store, primed):
    result = grace(primed, store, Clock(ISSUED + timedelta(hours=71)))
    stored = store.load_last_envelope()
    assert result.valid is True
    assert result.unreachable is True
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.envelope == stored.raw
    assert result.issued_at == ISSUED
    assert result.grace_until == ISSUED + timedelta(minutes=1) + timedelta(hours=72)


def test_grace_at_the_edge_of_the_window(root, store, primed):
    edge = ISSUED + timedelta(minutes=1) + timedelta(hours=72)
    assert grace(primed, store, Clock(edge)).valid
    with pytest.raises(ValidationFailure) as failure:
        grace(primed, store, Clock(edge + timedelta(seconds=1)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_grace_outside_the_window(root, store, primed):
    with pytest.raises(ValidationFailure) as failure:
        grace(primed, store, Clock(ISSUED + timedelta(hours=73)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_grace_does_not_save_or_extend(root, store, primed):
    before = store.load_last_envelope()
    grace(primed, store, Clock(ISSUED + timedelta(hours=10)))
    assert store.load_last_envelope() == before


def test_grace_with_a_stored_envelope_for_another_build(root, store, primed):
    with pytest.raises(ValidationFailure) as failure:
        grace(primed, store, Clock(ISSUED + timedelta(hours=1)), build_id=OTHER_BUILD_ID)
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED
    assert "build" in failure.value.detail


def _stored(app_key, store, *, build_id=DEFAULT_BUILD_ID, installation_id=None, **changes):
    installation_id = installation_id or store.get_or_create_installation_id()
    body = {"build_id": build_id, "installation_id": installation_id, "nonce": "n" * 43}
    raw = signed(app_key, success_payload(body, **changes))
    return StoredEnvelope(
        raw=raw,
        build_id=build_id,
        installation_id=installation_id,
        issued_at=ISSUED,
        received_at=ISSUED + timedelta(minutes=1),
    )


def test_grace_with_a_stored_envelope_for_another_installation(root, app_key, store):
    client = make_client(root, Server(unreachable))
    store.save_envelope(_stored(app_key, store, installation_id="another-installation"))
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED
    assert "installation" in failure.value.detail


def test_grace_checks_the_signed_payload_not_the_stored_labels(root, app_key, store):
    # Labels say this build and installation; the signed payload is for another build.
    client = make_client(root, Server(unreachable))
    envelope = _stored(app_key, store, build_id=OTHER_BUILD_ID)
    relabeled = StoredEnvelope(
        raw=envelope.raw,
        build_id=DEFAULT_BUILD_ID,
        installation_id=envelope.installation_id,
        issued_at=envelope.issued_at,
        received_at=envelope.received_at,
    )
    store.save_envelope(relabeled)
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_grace_refuses_stored_labels_for_another_build(root, app_key, store):
    # The signed payload is for this build, but the record says another: refuse a confused record.
    client = make_client(root, Server(unreachable))
    envelope = _stored(app_key, store)
    store.save_envelope(
        StoredEnvelope(
            raw=envelope.raw,
            build_id=OTHER_BUILD_ID,
            installation_id=envelope.installation_id,
            issued_at=envelope.issued_at,
            received_at=envelope.received_at,
        )
    )
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_grace_reverifies_the_signature(root, app_key, store):
    client = make_client(root, Server(unreachable))
    envelope = _stored(app_key, store)
    envelope.raw["payload"]["license_expires_at"] = "2099-01-01T00:00:00Z"  # edited after signing
    store.save_envelope(envelope)
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_grace_never_trusts_a_stored_failure(root, app_key, store):
    client = make_client(root, Server(unreachable))
    installation_id = store.get_or_create_installation_id()
    body = {"build_id": DEFAULT_BUILD_ID, "installation_id": installation_id, "nonce": "n" * 43}
    raw = signed(app_key, failure_payload(body, "LICENSE_REVOKED"))
    store.save_envelope(
        StoredEnvelope(
            raw, DEFAULT_BUILD_ID, installation_id, ISSUED, ISSUED + timedelta(minutes=1)
        )
    )
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_grace_with_a_stored_envelope_from_another_app(root, store):
    client = make_client(root, Server(unreachable))
    other = root.certify(app_id=OTHER_APP_ID)
    store.save_envelope(_stored(other, store, app_id=OTHER_APP_ID))
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_grace_without_a_stored_envelope(root, store):
    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, Server(unreachable)), store, Clock(ISSUED))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_clock_earlier_than_issued_at_refuses_grace(root, store, primed):
    # Review Focus: a clock rolled back to stretch grace. Up to 5 minutes of skew is tolerated.
    assert CLOCK_SKEW == timedelta(minutes=5)
    assert grace(primed, store, Clock(ISSUED - timedelta(minutes=4))).valid
    with pytest.raises(ValidationFailure) as failure:
        grace(primed, store, Clock(ISSUED - timedelta(minutes=5, seconds=1)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED
    assert "clock" in failure.value.detail


def test_clock_earlier_than_received_at_refuses_grace(root, app_key, store):
    client = make_client(root, Server(unreachable))
    envelope = _stored(app_key, store)
    received_late = StoredEnvelope(
        raw=envelope.raw,
        build_id=envelope.build_id,
        installation_id=envelope.installation_id,
        issued_at=envelope.issued_at,
        received_at=ISSUED + timedelta(hours=10),
    )
    store.save_envelope(received_late)
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(hours=2)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED
    assert "clock" in failure.value.detail


def test_a_forged_received_at_cannot_stretch_grace_past_issued_at(root, app_key, store):
    # received_at is local and unsigned; the signed issued_at caps the window too.
    client = make_client(root, Server(unreachable))
    envelope = _stored(app_key, store)
    forged = StoredEnvelope(
        raw=envelope.raw,
        build_id=envelope.build_id,
        installation_id=envelope.installation_id,
        issued_at=envelope.issued_at,
        received_at=ISSUED + timedelta(hours=100),
    )
    store.save_envelope(forged)
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(hours=101)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_grace_refuses_a_license_that_has_expired(root, app_key, store):
    client = make_client(root, Server(unreachable))
    store.save_envelope(
        _stored(app_key, store, license_expires_at=timestamp(ISSUED + timedelta(hours=2)))
    )
    assert grace(client, store, Clock(ISSUED + timedelta(hours=1))).valid
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(hours=3)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED
    assert "expired" in failure.value.detail


def test_dev_mode_never_falls_back_whatever_grace_hours_says(root, app_key, store):
    # Task 15 review minor 5: build_id=None forces grace_hours to 0.
    ok = Server(lambda body, request: (200, signed(app_key, success_payload(body))))
    client = make_client(root, ok)
    assert grace(client, store, Clock(ISSUED), build_id=None, sha=None, grace_hours=72).valid
    ok.answer = unreachable
    with pytest.raises(ValidationFailure) as failure:
        grace(client, store, Clock(ISSUED + timedelta(minutes=5)), build_id=None, sha=None)
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED
    assert "grace_hours=0" in failure.value.detail


@pytest.mark.parametrize(
    "received_at",
    [
        "0001-01-01T00:00:00+01:00",
        "0001-01-01T00:00:00+00:00",
        "1999-12-31T23:59:59+00:00",
        "9999-12-31T23:00:00-01:00",
        "9999-01-01T00:00:00+00:00",
    ],
)
def test_stored_received_at_out_of_range_is_rejected(app_key, store, received_at):
    data = _stored(app_key, store).to_json()
    data["received_at"] = received_at
    with pytest.raises(ValueError):
        StoredEnvelope.from_json(data)


def test_stored_received_at_is_normalized_to_utc(app_key, store):
    data = _stored(app_key, store).to_json()
    data["received_at"] = "2026-12-21T12:01:00+02:00"
    envelope = StoredEnvelope.from_json(data)
    assert envelope.received_at == ISSUED + timedelta(minutes=1)
    assert envelope.received_at.utcoffset() == timedelta(0)
    assert envelope.received_at.tzinfo is UTC


def test_far_past_received_at_on_disk_is_grace_expired_not_a_crash(root, app_key, store):
    data = _stored(app_key, store).to_json()
    data["received_at"] = "0001-01-01T00:00:00+01:00"
    store.path.mkdir(parents=True, exist_ok=True)
    (store.path / "license-envelope.json").write_text(json.dumps(data))
    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, Server(unreachable)), store, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_overflow_in_the_fallback_is_grace_expired(root, app_key, store):
    # A store (e.g. a custom backend) handing back a time at the edge of datetime's range.
    envelope = _stored(app_key, store)
    extreme = StoredEnvelope(
        raw=envelope.raw,
        build_id=envelope.build_id,
        installation_id=envelope.installation_id,
        issued_at=envelope.issued_at,
        received_at=datetime.min.replace(tzinfo=UTC),
    )

    class EdgeStore(FileInstallationStore):
        def load_last_envelope(self):
            return extreme

    edge = EdgeStore(store.path)
    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, Server(unreachable)), edge, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_zero_grace_never_falls_back(root, store, primed):
    # Even at the very moment the stored response was received.
    received_at = store.load_last_envelope().received_at
    with pytest.raises(ValidationFailure) as failure:
        grace(primed, store, Clock(received_at), grace_hours=0)
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED
    assert "grace_hours=0" in failure.value.detail


def test_grace_after_unreachable_5xx_and_timeout(root, store, primed):
    clock = Clock(ISSUED + timedelta(hours=1))
    primed_server_answers = [
        lambda body, request: httpx.Response(503),
        lambda body, request: (_ for _ in ()).throw(httpx.ReadTimeout("slow", request=request)),
    ]
    for answer in primed_server_answers:
        client = make_client(root, Server(answer))
        result = grace(client, store, clock)
        assert result.valid and result.unreachable


@pytest.mark.parametrize(
    ("status", "document"),
    [
        (200, {"payload": {"valid": False, "error": "LICENSE_INVALID", "nonce": "x"}}),
        (403, {"payload": {"valid": False, "error": "LICENSE_INVALID", "nonce": "x"}}),
    ],
    ids=["on-200", "on-403"],
)
def test_invalid_answers_do_not_fall_back(root, store, primed, status, document):
    # LokSTEP's own unsigned LICENSE_INVALID is definitive; it must not reach the stored envelope.
    # (Every other unauthenticated answer is an outage: rulings R30, R33.)
    server = Server(lambda body, request: (status, document))
    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, server), store, Clock(ISSUED + timedelta(hours=1)))
    assert failure.value.code is ErrorCode.LICENSE_RESPONSE_INVALID
    # Unsigned refusals are not authenticated, so they do not revoke the stored envelope.
    assert store.load_last_envelope() is not None


def test_missing_license_key(root, ok_server, store):
    for key in ("", None):
        with pytest.raises(ValidationFailure) as failure:
            grace(make_client(root, ok_server), store, Clock(ISSUED), key=key)
        assert failure.value.code is ErrorCode.LICENSE_REQUIRED
    assert ok_server.requests == []


def test_dev_mode_is_inferred_from_a_missing_build(root, ok_server, store):
    result = grace(make_client(root, ok_server), store, Clock(ISSUED), build_id=None, sha=None)
    assert result.valid
    body = ok_server.requests[0][1]
    assert body["dev_mode"] is True
    assert body["build_id"] is None and body["runtime_manifest_sha256"] is None


def test_validate_refuses_inconsistent_dev_mode_arguments(root, ok_server):
    client = make_client(root, ok_server)
    with pytest.raises(ValidationFailure):
        validate(client, dev_mode=True)
    with pytest.raises(ValidationFailure):
        validate(client, build_id=None)
    with pytest.raises(ValidationFailure):
        validate(client, installation_id="bad id!")
    assert ok_server.requests == []


# --- secrets -----------------------------------------------------------------------------------


def test_mask_license_key():
    assert mask_license_key(KEY) == "****" + KEY[-4:]
    assert mask_license_key("abcd") == "****"
    assert mask_license_key("") == "****"


def test_license_key_never_logged_or_in_details(root, app_key, store, primed, caplog):
    caplog.set_level(logging.DEBUG)
    details = []
    answers = [
        lambda body, request: (200, signed(app_key, success_payload(body))),
        lambda body, request: (403, signed(app_key, failure_payload(body, "LICENSE_REVOKED"))),
        lambda body, request: (
            400,
            {"error": "validation_error", "details": {"license_key": [KEY]}},
        ),
        lambda body, request: (403, {"payload": {"valid": False, "error": KEY, "nonce": KEY}}),
        lambda body, request: httpx.Response(503, text=KEY),
        lambda body, request: httpx.Response(418, text=KEY),
        unreachable,
    ]
    for answer in answers:
        client = make_client(root, Server(answer))
        details.append(validate(client).detail)
        try:
            grace(client, store, Clock(ISSUED + timedelta(hours=1)))
        except ValidationFailure as failure:
            details.append(failure.detail)
            details.append(str(failure))
    assert KEY not in caplog.text
    assert all(KEY not in detail for detail in details)
    assert KEY[-4:] in caplog.text  # masked key, for operators


def test_license_key_quoted_by_a_response_is_masked(root, caplog):
    # LokSTEP never echoes the key, but details quote response fields (here a certificate's
    # app_id); whatever a response holds, the key never reaches a detail or a log line.
    caplog.set_level(logging.DEBUG)
    echoing = root.certify(app_id=KEY)
    server = Server(lambda body, request: (200, signed(echoing, success_payload(body, app_id=KEY))))
    result = validate(make_client(root, server))
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert KEY not in result.detail
    assert mask_license_key(KEY) in result.detail
    assert KEY not in caplog.text

    # --- nothing but ValidationFailure escapes ---------------------------------------------------
    assert result.unreachable is True


def test_unexpected_transport_exception_is_unreachable_not_a_traceback(root):
    def answer(body, request):
        raise RuntimeError("surprise")

    result = validate(make_client(root, Server(answer)))
    assert result.code is ErrorCode.LICENSE_API_UNAVAILABLE
    assert result.unreachable is True


class BrokenStore:
    def __init__(self, *, fail_id=False, fail_load=False, fail_save=False, fail_clear=False):
        self.fail_id, self.fail_load, self.fail_save, self.fail_clear = (
            fail_id,
            fail_load,
            fail_save,
            fail_clear,
        )
        self.saved = None

    def get_or_create_installation_id(self) -> str:
        if self.fail_id:
            raise RuntimeError("database is down")
        return INSTALLATION

    def load_last_envelope(self):
        if self.fail_load:
            raise RuntimeError("database is down")
        return None

    def save_envelope(self, env):
        if self.fail_save:
            raise RuntimeError("database is down")
        self.saved = env

    def clear_envelope(self):
        if self.fail_clear:
            raise RuntimeError("database is down")


def test_store_errors_never_escape(root, app_key, ok_server):
    clock = Clock(ISSUED)
    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, ok_server), BrokenStore(fail_id=True), clock)
    assert failure.value.code is ErrorCode.INSTALLATION_ID_UNAVAILABLE

    assert grace(make_client(root, ok_server), BrokenStore(fail_save=True), clock).valid

    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, Server(unreachable)), BrokenStore(fail_load=True), clock)
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED

    revoked = Server(
        lambda body, request: (403, signed(app_key, failure_payload(body, "LICENSE_REVOKED")))
    )
    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, revoked), BrokenStore(fail_clear=True), clock)
    assert failure.value.code is ErrorCode.LICENSE_REVOKED


def test_store_returning_a_bad_installation_id(root, ok_server):
    class Bad(BrokenStore):
        def get_or_create_installation_id(self):
            return "not valid!"

    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, ok_server), Bad(), Clock(ISSUED))
    assert failure.value.code is ErrorCode.INSTALLATION_ID_UNAVAILABLE
    assert ok_server.requests == []


def test_store_returning_garbage_envelope(root):
    class Garbage(BrokenStore):
        def load_last_envelope(self):
            return {"not": "a StoredEnvelope"}

    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, Server(unreachable)), Garbage(), Clock(ISSUED))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED


def test_now_returning_a_naive_datetime_is_a_caller_error(root, ok_server, store):
    # Like verify_envelope's naive issued_at: a programming mistake, not something a network sends.
    with pytest.raises(TypeError):
        grace(make_client(root, ok_server), store, lambda: datetime(2026, 12, 21))


# --- client construction -----------------------------------------------------------------------


@pytest.mark.parametrize(
    ("base_url", "path"),
    [
        ("https://lokstep-api.test/api", PATH),
        ("HTTPS://lokstep-api.test", PATH),
        ("https://lokstep-api.test:443", PATH),
        ("ftp://lokstep-api.test", PATH),
        (DEFAULT_BASE_URL, "//evil.test/x"),
        (DEFAULT_BASE_URL, "relative/path"),
        (DEFAULT_BASE_URL, "/a?b"),
        (DEFAULT_BASE_URL, "/a#b"),
        (DEFAULT_BASE_URL, "/a\x00"),
    ],
)
def test_client_refuses_anything_but_an_origin_and_a_plain_path(base_url, path):
    with pytest.raises(ValueError):
        LicenseClient(base_url, path, Root().keyring(), DEFAULT_APP_ID)


def test_client_from_manifest_uses_the_verified_api_config(tmp_path, root, app_key):
    written = write_manifests(tmp_path / "lokstep", root=root, runtime=runtime_manifest())
    manifest = load_runtime_manifest(written.directory, root.keyring(), DEFAULT_APP_ID)
    server = Server(lambda body, request: (200, signed(app_key, success_payload(body))))
    http = httpx.Client(transport=httpx.MockTransport(server.handler))
    client = LicenseClient.from_manifest(manifest, root.keyring(), http=http)
    assert client.url == manifest.api.license_validation_url
    assert client.app_id == manifest.build.app_id
    result = client.validate(
        license_key=KEY,
        installation_id=INSTALLATION,
        build_id=manifest.build.id,
        manifest_sha256=manifest.sha256,
        dev_mode=False,
    )
    assert result.valid
    assert server.requests[0][1]["runtime_manifest_sha256"] == manifest.sha256


# --- dev mode ----------------------------------------------------------------------------------


def test_production_api_origin_is_a_normalized_https_origin():
    assert origin_of(PRODUCTION_API_ORIGIN) == PRODUCTION_API_ORIGIN
    assert PRODUCTION_API_ORIGIN.startswith("https://")
    assert DEV_MODE_LICENSE_PATH == "/api/v1/runtime/license/validate/"


@pytest.mark.parametrize(
    ("value", "expected"),
    [("1", True), ("true", False), ("0", False), ("", False), (" 1", False), (None, False)],
)
def test_dev_mode_needs_exactly_one(tmp_path, value, expected):
    env = {} if value is None else {"LOKSTEP_DEV_MODE": value}
    assert dev_mode_enabled(env, tmp_path / "lokstep") is expected


@pytest.mark.parametrize(
    "name",
    ["runtime-manifest.json", "runtime-manifest.json.sig", "checksums.json", "checksums.json.sig"],
)
def test_dev_mode_is_off_when_any_manifest_file_is_present(tmp_path, name):
    directory = tmp_path / "lokstep"
    directory.mkdir()
    (directory / name).write_text("{}")
    assert dev_mode_enabled({"LOKSTEP_DEV_MODE": "1"}, directory) is False


def test_dev_mode_is_off_for_a_dangling_manifest_symlink(tmp_path):
    directory = tmp_path / "lokstep"
    directory.mkdir()
    (directory / "runtime-manifest.json").symlink_to(tmp_path / "missing")
    assert dev_mode_enabled({"LOKSTEP_DEV_MODE": "1"}, directory) is False


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads any directory")
def test_dev_mode_is_off_when_the_manifest_directory_cannot_be_checked(tmp_path):
    directory = tmp_path / "lokstep"
    directory.mkdir()
    directory.chmod(0)
    try:
        assert dev_mode_enabled({"LOKSTEP_DEV_MODE": "1"}, directory) is False
    finally:
        directory.chmod(0o700)


def test_dev_mode_client_uses_production_origin_and_keyring(tmp_path, root, monkeypatch):
    override = tmp_path / "keyring.json"
    override.write_text(json.dumps(root.keyring_json()))
    env = {
        "LOKSTEP_DEV_MODE": "1",
        "LOKSTEP_RUNTIME_KEYRING": str(override),
        "LOKSTEP_API_URL": DEFAULT_BASE_URL,
        "LOKSTEP_API_BASE_URL": DEFAULT_BASE_URL,
    }
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    client = dev_mode_client(DEFAULT_APP_ID, env=env)
    assert client.url == PRODUCTION_API_ORIGIN + DEV_MODE_LICENSE_PATH
    assert client.keyring is PRODUCTION_KEYRING
    client = dev_mode_client(DEFAULT_APP_ID)  # os.environ
    assert client.url == PRODUCTION_API_ORIGIN + DEV_MODE_LICENSE_PATH
    assert client.keyring is PRODUCTION_KEYRING
    assert client.app_id == DEFAULT_APP_ID


def test_dev_mode_validates_against_the_test_hooks(tmp_path, root, app_key):
    override = tmp_path / "keyring.json"
    override.write_text(json.dumps(root.keyring_json()))
    server = Server(lambda body, request: (200, signed(app_key, success_payload(body))))
    http = httpx.Client(transport=httpx.MockTransport(server.handler))
    env = {"LOKSTEP_RUNTIME_KEYRING": str(override)}
    with _testing.allow_keyring_override(), _testing.override_dev_mode_api_origin(DEFAULT_BASE_URL):
        client = dev_mode_client(DEFAULT_APP_ID, env=env, http=http)
    assert client.url == URL
    assert root.kid in client.keyring.roots
    store = FileInstallationStore(tmp_path / "state")
    result = grace(client, store, Clock(ISSUED), build_id=None, sha=None, grace_hours=0)
    assert result.valid
    body = server.requests[0][1]
    assert body["dev_mode"] is True and body["build_id"] is None
    # The hooks are scoped.
    assert _testing.DEV_MODE_API_ORIGIN is None
    assert dev_mode_client(DEFAULT_APP_ID, env=env).url == PRODUCTION_API_ORIGIN + PATH


def test_dev_mode_origin_hook_requires_an_origin():
    with pytest.raises(ValueError):
        with _testing.override_dev_mode_api_origin("https://lokstep-api.test/api"):
            pass


def test_dev_mode_refusal_is_definitive(root, app_key, store):
    server = Server(
        lambda body, request: (
            403,
            signed(app_key, failure_payload(body, "DEV_MODE_LICENSE_REQUIRED")),
        )
    )
    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, server), store, Clock(ISSUED), build_id=None, sha=None)
    assert failure.value.code is ErrorCode.DEV_MODE_LICENSE_REQUIRED


# --- the file installation store ---------------------------------------------------------------


def test_file_store_is_an_installation_store(store):
    assert isinstance(store, InstallationStore)


def test_file_store_creates_its_id_once_and_reuses_it(tmp_path):
    directory = tmp_path / "state"
    first = FileInstallationStore(directory).get_or_create_installation_id()
    assert re.fullmatch(
        r"[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}", first
    )
    assert FileInstallationStore(directory).get_or_create_installation_id() == first
    assert FileInstallationStore(directory).get_or_create_installation_id() == first
    id_file = directory / "installation-id"
    assert id_file.read_text() == first
    assert stat.S_IMODE(id_file.stat().st_mode) == 0o600
    assert not [p for p in directory.iterdir() if p.name.endswith(".tmp")]


def test_file_store_threads_converge_on_one_id(tmp_path):
    directory = tmp_path / "state"
    barrier = threading.Barrier(16)
    ids = []

    def worker():
        store = FileInstallationStore(directory)
        barrier.wait()
        ids.append(store.get_or_create_installation_id())

    threads = [threading.Thread(target=worker) for _ in range(16)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert len(ids) == 16
    assert len(set(ids)) == 1


def test_file_store_processes_converge_on_one_id(tmp_path):
    directory = tmp_path / "state"
    go = tmp_path / "go"
    script = (
        "import os, sys, time\n"
        "from lokstep_runtime.installation import FileInstallationStore\n"
        "while not os.path.exists(sys.argv[2]): time.sleep(0.001)\n"
        "print(FileInstallationStore(sys.argv[1]).get_or_create_installation_id())\n"
    )
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    procs = [
        subprocess.Popen(
            [sys.executable, "-c", script, str(directory), str(go)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=env,
        )
        for _ in range(8)
    ]
    go.write_text("")
    outputs = [proc.communicate(timeout=60) for proc in procs]
    assert all(proc.returncode == 0 for proc in procs), outputs
    ids = {out.strip() for out, _ in outputs}
    assert len(ids) == 1
    assert ids == {(directory / "installation-id").read_text()}


def test_file_store_rereads_after_losing_the_race(tmp_path, monkeypatch):
    directory = tmp_path / "state"
    store = FileInstallationStore(directory)
    real_read = FileInstallationStore._read_id
    calls = []

    def read_once_missing(self):
        calls.append(1)
        if len(calls) == 1:
            # Another process creates the ID between our first look and taking the lock.
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "installation-id").write_text("winner-id")
            return None
        return real_read(self)

    monkeypatch.setattr(FileInstallationStore, "_read_id", read_once_missing)
    assert store.get_or_create_installation_id() == "winner-id"


@pytest.mark.parametrize("content", [b"", b"has space", b"x" * 65, b"\xff", b"a_b"])
def test_file_store_refuses_a_corrupt_id(tmp_path, content):
    directory = tmp_path / "state"
    directory.mkdir()
    (directory / "installation-id").write_bytes(content)
    with pytest.raises(ValidationFailure) as failure:
        FileInstallationStore(directory).get_or_create_installation_id()
    assert failure.value.code is ErrorCode.INSTALLATION_ID_UNAVAILABLE


def test_file_store_refuses_an_unusable_directory(tmp_path):
    blocker = tmp_path / "state"
    blocker.write_text("a file, not a directory")
    with pytest.raises(ValidationFailure) as failure:
        FileInstallationStore(blocker).get_or_create_installation_id()
    assert failure.value.code is ErrorCode.INSTALLATION_ID_UNAVAILABLE


def test_file_store_envelope_round_trip(app_key, store):
    assert store.load_last_envelope() is None
    envelope = _stored(app_key, store)
    store.save_envelope(envelope)
    assert store.load_last_envelope() == envelope
    envelope_file = store.path / "license-envelope.json"
    assert stat.S_IMODE(envelope_file.stat().st_mode) == 0o600
    store.clear_envelope()
    assert store.load_last_envelope() is None
    store.clear_envelope()  # idempotent


@pytest.mark.parametrize(
    "content",
    [
        b"",
        b"{",
        b"[]",
        b'{"format": 1}',
        b'{"format": 2, "raw": {}, "build_id": null, "installation_id": "a", '
        b'"issued_at": "2026-12-21T10:00:00Z", "received_at": "2026-12-21T10:00:00+00:00"}',
        b'{"format": 1, "raw": {}, "build_id": null, "installation_id": "a", '
        b'"issued_at": "2026-12-21T10:00:00Z", "received_at": "2026-12-21T10:00:00"}',
        b'{"format": 1, "raw": [], "build_id": null, "installation_id": "a", '
        b'"issued_at": "2026-12-21T10:00:00Z", "received_at": "2026-12-21T10:00:00+00:00"}',
        b"\xff\xfe",
    ],
)
def test_file_store_treats_a_corrupt_envelope_as_none(store, content, caplog):
    store.path.mkdir(parents=True, exist_ok=True)
    (store.path / "license-envelope.json").write_bytes(content)
    assert store.load_last_envelope() is None


def test_corrupt_stored_envelope_falls_toward_revalidation(root, ok_server, store):
    store.path.mkdir(parents=True, exist_ok=True)
    (store.path / "license-envelope.json").write_bytes(b"{garbage")
    result = grace(make_client(root, ok_server), store, Clock(ISSUED))
    assert result.valid
    assert store.load_last_envelope() is not None


def test_stored_envelope_json_round_trip(app_key, store):
    envelope = _stored(app_key, store)
    assert StoredEnvelope.from_json(envelope.to_json()) == envelope
    data = envelope.to_json()
    assert data["issued_at"] == "2026-12-21T10:00:00Z"
    json.dumps(data)  # plain JSON


def test_stored_envelope_needs_aware_datetimes(app_key, store):
    envelope = _stored(app_key, store)
    with pytest.raises(ValueError):
        StoredEnvelope(envelope.raw, None, "a", datetime(2026, 1, 1), envelope.received_at)
    with pytest.raises(ValueError):
        StoredEnvelope(envelope.raw, None, "a", envelope.issued_at, datetime(2026, 1, 1))


def test_public_names_are_exported():
    import lokstep_runtime.installation as installation
    import lokstep_runtime.licensing as licensing

    for name in ("InstallationStore", "FileInstallationStore", "StoredEnvelope"):
        assert name in installation.__all__
    for name in (
        "LicenseClient",
        "LicenseResult",
        "validate_with_grace",
        "dev_mode_enabled",
        "dev_mode_client",
        "PRODUCTION_API_ORIGIN",
        "DEV_MODE_LICENSE_PATH",
        "StoredEnvelope",
    ):
        assert name in licensing.__all__
    assert Path(installation.__file__).parent.name == "installation"


# --- ruling R33: only authenticated answers are definitive ------------------------------------


@pytest.mark.parametrize(
    "answer",
    [
        lambda body, request: httpx.Response(200, text="<html>captive portal</html>"),
        lambda body, request: httpx.Response(204),
        lambda body, request: (200, {"payload": {"valid": False, "error": "LICENSE_REVOKED"}}),
    ],
    ids=["html-200", "204", "unsigned-claim-200"],
)
def test_unauthenticated_answers_start_grace_and_keep_the_stored_envelope(
    root, store, primed, answer
):
    server = Server(answer)
    result = grace(make_client(root, server), store, Clock(ISSUED + timedelta(hours=2)))
    assert result.valid is True and result.unreachable is True
    assert store.load_last_envelope() is not None


def test_forged_valid_without_a_stored_answer_is_never_accepted(root, store):
    forger = Root(kid=root.kid).certify(app_id=DEFAULT_APP_ID)
    server = Server(lambda body, request: (200, signed(forger, success_payload(body))))
    with pytest.raises(ValidationFailure) as failure:
        grace(make_client(root, server), store, Clock(ISSUED))
    assert failure.value.code is ErrorCode.LICENSE_GRACE_EXPIRED
    assert store.load_last_envelope() is None
