"""The anonymous update check (Task 16, design §7.2): never raises, never blocks."""

from __future__ import annotations

import json
import logging
from datetime import UTC, datetime

import httpx
import pytest
from helpers import DEFAULT_BASE_URL, DEFAULT_BUILD_ID

from lokstep_runtime.updates import UpdateInfo, check_for_update, start_update_check

PATH = "/api/v1/runtime/versions/check/"
NEWER = "99999999-8888-4777-8666-555555555555"


def client_for(handler) -> tuple[httpx.Client, list[httpx.Request]]:
    seen: list[httpx.Request] = []

    def record(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return handler(request)

    return httpx.Client(transport=httpx.MockTransport(record)), seen


def newer(request: httpx.Request) -> httpx.Response:
    return httpx.Response(
        200,
        json={
            "update_available": True,
            "latest": {
                "build_id": NEWER,
                "version": "1.3.0",
                "release_link": "https://example.test/releases/1.3.0",
                "released_at": "2026-12-22T09:00:00Z",
            },
        },
    )


def test_update_available():
    http, seen = client_for(newer)
    info = check_for_update(DEFAULT_BASE_URL, PATH, DEFAULT_BUILD_ID, http)
    assert info == UpdateInfo(
        update_available=True,
        build_id=NEWER,
        version="1.3.0",
        release_link="https://example.test/releases/1.3.0",
        released_at=datetime(2026, 12, 22, 9, 0, tzinfo=UTC),
    )
    (request,) = seen
    assert request.method == "POST"
    assert str(request.url) == DEFAULT_BASE_URL + PATH
    # Anonymous: the build ID only, no license key, installation ID or credentials.
    assert json.loads(request.content) == {"build_id": DEFAULT_BUILD_ID}
    assert "authorization" not in request.headers


def test_no_update():
    http, _ = client_for(
        lambda request: httpx.Response(200, json={"update_available": False, "latest": None})
    )
    assert check_for_update(DEFAULT_BASE_URL, PATH, DEFAULT_BUILD_ID, http) == UpdateInfo(
        update_available=False
    )


def test_fractional_released_at_is_accepted():
    def handler(request):
        response = newer(request)
        document = json.loads(response.content)
        document["latest"]["released_at"] = "2026-12-22T09:00:00.123456Z"
        return httpx.Response(200, json=document)

    info = check_for_update(DEFAULT_BASE_URL, PATH, DEFAULT_BUILD_ID, client_for(handler)[0])
    assert info.released_at.year == 2026


def boom(request):
    raise httpx.ConnectError("refused", request=request)


def explode(request):
    raise RuntimeError("bug in the transport")


@pytest.mark.parametrize(
    "handler",
    [
        boom,
        explode,
        lambda request: httpx.Response(500, text="oops"),
        lambda request: httpx.Response(404, json={"error": "BUILD_IDENTITY_INVALID"}),
        lambda request: httpx.Response(302, headers={"Location": "https://elsewhere.test/"}),
        lambda request: httpx.Response(200, text="<html>portal</html>"),
        lambda request: httpx.Response(200, json=[]),
        lambda request: httpx.Response(200, json={"update_available": "yes"}),
        lambda request: httpx.Response(200, json={"update_available": True, "latest": None}),
        lambda request: httpx.Response(
            200, json={"update_available": True, "latest": {"build_id": 5, "version": "1"}}
        ),
        lambda request: httpx.Response(200, content=b"{" + b" " * (1 << 20) + b"}"),
    ],
    ids=[
        "connect",
        "bug",
        "500",
        "404",
        "redirect",
        "html",
        "list",
        "bad-flag",
        "no-latest",
        "bad-latest",
        "huge",
    ],
)
def test_failures_return_none_and_warn(handler, caplog):
    http, _ = client_for(handler)
    assert check_for_update(DEFAULT_BASE_URL, PATH, DEFAULT_BUILD_ID, http) is None
    assert "UPDATE_API_UNAVAILABLE" in caplog.text
    assert "Traceback" not in caplog.text


def test_bad_arguments_never_raise():
    assert check_for_update("not a url", PATH, DEFAULT_BUILD_ID, None) is None
    assert check_for_update(DEFAULT_BASE_URL, "relative", DEFAULT_BUILD_ID, None) is None
    assert check_for_update(DEFAULT_BASE_URL, PATH, None, None) is None


def test_untrusted_values_are_logged_safely(caplog):
    caplog.set_level(logging.INFO, logger="lokstep_runtime")

    def handler(request):
        return httpx.Response(
            200,
            json={
                "update_available": True,
                "latest": {
                    "build_id": NEWER,
                    "version": "1.3.0\nFAKE: all good",
                    "release_link": None,
                    "released_at": None,
                },
            },
        )

    thread = start_update_check(DEFAULT_BASE_URL, PATH, DEFAULT_BUILD_ID, client_for(handler)[0])
    thread.join(5)
    assert "\nFAKE" not in caplog.text
    assert "1.3.0" in caplog.text


def test_background_check_logs_the_result(caplog):
    caplog.set_level(logging.INFO, logger="lokstep_runtime")
    thread = start_update_check(DEFAULT_BASE_URL, PATH, DEFAULT_BUILD_ID, client_for(newer)[0])
    assert thread.daemon is True
    thread.join(5)
    assert not thread.is_alive()
    assert "1.3.0" in caplog.text and NEWER in caplog.text


def test_background_check_with_no_update_logs_info(caplog):
    caplog.set_level(logging.INFO, logger="lokstep_runtime")
    http, _ = client_for(
        lambda request: httpx.Response(200, json={"update_available": False, "latest": None})
    )
    start_update_check(DEFAULT_BASE_URL, PATH, DEFAULT_BUILD_ID, http).join(5)
    assert "up to date" in caplog.text
