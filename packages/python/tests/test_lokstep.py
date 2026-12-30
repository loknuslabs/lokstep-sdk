from __future__ import annotations

import json

import httpx2
import pytest

from lokstep import LokSTEP, LokSTEPError, RegistrationClosedError
from lokstep.config import LokSTEPConfig
from lokstep.logging import redact

APP_ID = "11111111-1111-1111-1111-111111111111"


def _json(body: dict, status: int = 200, headers: dict | None = None) -> httpx2.Response:
    return httpx2.Response(
        status, json=body, headers=headers or {"content-type": "application/json"}
    )


def test_calls_the_hosted_api_by_default() -> None:
    calls: list[httpx2.Request] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        calls.append(request)
        return _json({"count": 0, "results": []})

    with LokSTEP(APP_ID, transport=httpx2.MockTransport(handler)) as lokstep:
        lokstep.public.testimonials.list()
    assert calls[0].url.host == "api.lokstep.net"
    assert LokSTEPConfig(application_id=APP_ID).base_url == "https://api.lokstep.net"


def test_configuration_validation() -> None:
    with pytest.raises(ValueError, match="application_id"):
        LokSTEP("  ")
    with pytest.raises(ValueError, match="base_url"):
        LokSTEP(APP_ID, base_url="ftp://example.com")
    with pytest.raises(ValueError, match="timeout"):
        LokSTEP(APP_ID, timeout=0)


def test_public_testimonials_omit_credentials() -> None:
    calls: list[httpx2.Request] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        calls.append(request)
        return _json({"count": 0, "results": []})

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        api_key="lk_prefix.secret",
        retries=0,
        transport=httpx2.MockTransport(handler),
    ) as lokstep:
        page = lokstep.public.testimonials.list()
    assert page.count == 0
    assert calls[0].url.path == "/api/v1/public/discover/testimonials/"
    assert calls[0].url.params["app"] == APP_ID
    assert "authorization" not in calls[0].headers
    assert calls[0].headers["user-agent"] == "lokstep-sdk-python/1.6.0"


def test_public_apps_search() -> None:
    calls: list[httpx2.Request] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        calls.append(request)
        return _json({"count": 1, "results": []})

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        retries=0,
        transport=httpx2.MockTransport(handler),
    ) as lokstep:
        page = lokstep.public.products.list(search="demo")
    assert page.count == 1
    assert calls[0].url.params["search"] == "demo"
    assert "authorization" not in calls[0].headers


def test_unsupported_public_modules() -> None:
    lokstep = LokSTEP(APP_ID, retries=0, transport=httpx2.MockTransport(lambda request: _json({})))
    with pytest.raises(LokSTEPError, match="OpenAPI contract") as caught:
        lokstep.public.pricing.list()
    assert caught.value.code == "unsupported"
    for resource in (lokstep.public.features, lokstep.public.announcements):
        with pytest.raises(LokSTEPError) as error:
            resource.list()
        assert error.value.code == "unsupported"
    lokstep.close()


def _recording_client(response_body: dict, status: int = 200, **kwargs):
    calls: list[httpx2.Request] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        calls.append(request)
        return _json(response_body, status)

    client = LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        retries=0,
        transport=httpx2.MockTransport(handler),
        **kwargs,
    )
    return client, calls


def test_public_downloads_request_latest_builds() -> None:
    client, calls = _recording_client({"count": 0, "results": []})
    with client:
        client.public.downloads.list(platform="windows")
    assert calls[0].url.path == "/api/v1/public/builds/"
    assert calls[0].url.params["app"] == APP_ID
    assert calls[0].url.params["latest"] == "true"
    assert calls[0].url.params["platform"] == "windows"
    assert "authorization" not in calls[0].headers


def test_public_changelog_requests_full_history() -> None:
    client, calls = _recording_client({"count": 0, "results": []})
    with client:
        client.public.changelog.list(component="client", page_size=5)
    assert "latest" not in calls[0].url.params
    assert calls[0].url.params["component"] == "client"
    assert calls[0].url.params["page_size"] == "5"


def test_public_questions_and_posts_by_category() -> None:
    client, calls = _recording_client({"count": 0, "results": []})
    category = "11111111-1111-4111-8111-111111111111"
    with client:
        client.public.faq.categories()
        client.public.blog.categories()
        client.public.faq.list(category=category, page=2)
        client.public.blog.list()
    base = "/api/v1/public/discover"
    assert [call.url.path for call in calls] == [
        f"{base}/faq-categories/",
        f"{base}/blog-categories/",
        f"{base}/faqs/",
        f"{base}/blog-posts/",
    ]
    assert calls[2].url.params["category"] == category
    assert "category" not in calls[3].url.params


def test_start_trial_posts_the_configured_app() -> None:
    license_body = {
        "key": "k",
        "app": APP_ID,
        "is_unclaimed": False,
        "terms_pending": False,
        "created_at": "2026-01-01T00:00:00Z",
        "activations": [],
    }
    client, calls = _recording_client(license_body, 201, access_token="jwt-token")
    with client:
        client.licensing.start_trial()
    assert calls[0].method == "POST"
    assert calls[0].url.path == "/api/v1/licenses/trial/"
    assert json.loads(calls[0].content) == {"app": APP_ID}
    assert calls[0].headers["authorization"] == "Bearer jwt-token"


def test_issue_bulk_defaults_to_beta_keys() -> None:
    client, calls = _recording_client({"count": 0, "results": []}, 201, access_token="jwt-token")
    with client:
        client.licensing.issue_bulk(recipients=["a@example.com"])
    body = json.loads(calls[0].content)
    assert calls[0].url.path == "/api/v1/licenses/bulk/"
    assert body["license_type"] == "beta"
    assert body["send_email"] is True
    assert body["recipients"] == ["a@example.com"]
    assert body["app"] == APP_ID


def test_claim_posts_the_key() -> None:
    license_body = {
        "key": "abc",
        "app": APP_ID,
        "is_unclaimed": False,
        "terms_pending": False,
        "created_at": "2026-01-01T00:00:00Z",
        "activations": [],
    }
    client, calls = _recording_client(license_body, access_token="jwt-token")
    with client:
        client.licensing.claim("abc")
    assert calls[0].url.path == "/api/v1/licenses/claim/"
    assert json.loads(calls[0].content) == {"key": "abc"}


def test_update_release_notes_patches_by_version() -> None:
    client, calls = _recording_client([], access_token="jwt-token")
    with client:
        client.builds.update_release_notes(
            version_number="2.0.0", component="client", release_notes="Fixes"
        )
    assert calls[0].method == "PATCH"
    assert calls[0].url.path == "/api/v1/builds/release-notes/"
    assert json.loads(calls[0].content) == {
        "app": APP_ID,
        "version_number": "2.0.0",
        "component": "client",
        "release_notes": "Fixes",
    }


def test_api_key_is_preferred_over_bearer_token() -> None:
    calls: list[httpx2.Request] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        calls.append(request)
        return _json({"count": 0, "results": []})

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        api_key="lk_prefix.secret",
        access_token="jwt-token",
        retries=0,
        transport=httpx2.MockTransport(handler),
    ) as lokstep:
        lokstep.builds.list()
    assert calls[0].headers["authorization"] == "Api-Key lk_prefix.secret"


def test_bearer_token_and_error_normalization() -> None:
    def handler(request: httpx2.Request) -> httpx2.Response:
        return _json(
            {
                "detail": "License not found",
                "traceback": 'Traceback (most recent call last):\n  File "app.py"',
            },
            status=404,
            headers={"content-type": "application/json", "x-request-id": "req-1"},
        )

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        access_token="jwt-token",
        retries=0,
        transport=httpx2.MockTransport(handler),
    ) as lokstep:
        with pytest.raises(LokSTEPError) as caught:
            lokstep.licensing.list()
    error = caught.value
    assert error.status == 404
    assert str(error) == "License not found"
    assert "Traceback" not in str(error)
    assert error.request_id == "req-1"
    assert error.retryable is False


def test_authenticated_call_requires_credentials() -> None:
    lokstep = LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        retries=0,
        transport=httpx2.MockTransport(lambda request: _json({})),
    )
    with pytest.raises(LokSTEPError) as caught:
        lokstep.feedback.list()
    assert caught.value.code == "authentication_required"
    lokstep.close()


def test_retries_get_but_not_post() -> None:
    calls: list[httpx2.Request] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        calls.append(request)
        if len(calls) == 1:
            return _json(
                {"detail": "slow down"},
                status=429,
                headers={"content-type": "application/json", "retry-after": "0"},
            )
        return _json({"count": 0, "results": []})

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        api_key="lk_prefix.secret",
        retries=1,
        retry_base_delay_ms=0,
        transport=httpx2.MockTransport(handler),
    ) as lokstep:
        lokstep.builds.list()
    assert len(calls) == 2

    claim_calls: list[httpx2.Request] = []

    def claim_handler(request: httpx2.Request) -> httpx2.Response:
        claim_calls.append(request)
        return _json({"detail": "unavailable"}, status=503)

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        api_key="lk_prefix.secret",
        retries=2,
        retry_base_delay_ms=0,
        transport=httpx2.MockTransport(claim_handler),
    ) as lokstep:
        with pytest.raises(LokSTEPError) as caught:
            lokstep.licensing.claim("00000000-0000-4000-8000-000000000000")
    assert caught.value.status == 503
    assert len(claim_calls) == 1
    assert claim_calls[0].headers["authorization"] == "Api-Key lk_prefix.secret"


def test_timeout() -> None:
    class TimeoutTransport(httpx2.BaseTransport):
        def handle_request(self, request: httpx2.Request) -> httpx2.Response:
            raise httpx2.TimeoutException("timed out")

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        retries=0,
        transport=TimeoutTransport(),
    ) as lokstep:
        with pytest.raises(LokSTEPError) as caught:
            lokstep.public.products.list()
    assert caught.value.code == "timeout"
    assert caught.value.retryable is True


def test_log_redaction_and_cache() -> None:
    assert redact(
        {"authorization": "Api-Key lk_prefix.secret", "endpoint": "/api/v1/builds/"},
        ["lk_prefix.secret"],
    ) == {
        "authorization": "[redacted]",
        "endpoint": "/api/v1/builds/",
    }
    lines: list[str] = []

    class Capture:
        def debug(self, message: str, fields: dict | None = None) -> None:
            lines.append(str(fields))

    def handler(request: httpx2.Request) -> httpx2.Response:
        return _json({"count": 0, "results": []})

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        api_key="lk_prefix.secret",
        retries=0,
        logger=Capture(),
        transport=httpx2.MockTransport(handler),
    ) as lokstep:
        lokstep.builds.list()
    assert "lk_prefix.secret" not in "\n".join(lines)
    assert "/api/v1/builds/" in "\n".join(lines)

    calls: list[httpx2.Request] = []

    def cached(request: httpx2.Request) -> httpx2.Response:
        calls.append(request)
        return _json(
            {"count": 0, "results": []},
            headers={"content-type": "application/json", "cache-control": "max-age=60"},
        )

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        retries=0,
        cache=True,
        transport=httpx2.MockTransport(cached),
    ) as lokstep:
        lokstep.public.testimonials.list()
        lokstep.public.testimonials.list()
    assert len(calls) == 1


_CLOSED = {
    "detail": "This application is not accepting registrations yet.",
    "code": "registration_closed",
    "registration_mode": "private",
}


def test_registration_status_reads_the_configured_app_without_credentials() -> None:
    body = {
        "app": APP_ID,
        "mode": "beta",
        "accepting_registration": False,
        "requires_invitation": True,
        "beta_full": False,
        "message": "Invite only.",
    }
    client, calls = _recording_client(body, 200, api_key="lk_prefix.secret")
    with client:
        status = client.registration.status()
    assert calls[0].method == "GET"
    assert calls[0].url.path == f"/api/v1/public/apps/{APP_ID}/registration/"
    assert "authorization" not in calls[0].headers
    assert status.requires_invitation is True
    assert status.mode == "beta"


def test_register_is_anonymous_and_scoped_to_the_configured_app() -> None:
    client, calls = _recording_client({"message": "ok"}, 202, api_key="lk_prefix.secret")
    with client:
        result = client.registration.register(
            email="a@example.com", password="ValidPass123!", first_name="Ada"
        )
    assert calls[0].method == "POST"
    assert calls[0].url.path == "/api/v1/user/register/"
    assert "authorization" not in calls[0].headers
    assert json.loads(calls[0].content) == {
        "email": "a@example.com",
        "password": "ValidPass123!",
        "first_name": "Ada",
        "app": APP_ID,
    }
    assert result.message == "ok"


def test_register_works_without_credentials() -> None:
    client, _ = _recording_client({"message": "ok"}, 202)
    with client:
        assert client.registration.register(email="a@example.com", password="x").message == "ok"


def test_register_sends_the_beta_invitation_token() -> None:
    client, calls = _recording_client({"message": "ok"}, 202)
    with client:
        client.registration.register(
            email="a@example.com", password="ValidPass123!", invitation_token="tok"
        )
    body = json.loads(calls[0].content)
    assert body["invitation_token"] == "tok"
    assert "invitationToken" not in body


def test_register_can_target_another_app() -> None:
    other = "22222222-2222-2222-2222-222222222222"
    client, calls = _recording_client({"message": "ok"}, 202)
    with client:
        client.registration.register(email="a@example.com", password="x", app=other)
    assert json.loads(calls[0].content)["app"] == other


def test_private_application_raises_registration_closed_error() -> None:
    client, _ = _recording_client(_CLOSED, 403)
    with client, pytest.raises(RegistrationClosedError) as caught:
        client.registration.register(email="a@example.com", password="ValidPass123!")
    error = caught.value
    assert isinstance(error, LokSTEPError)
    assert error.status == 403
    assert error.code == "registration_closed"
    assert error.registration_mode == "private"
    assert error.retryable is False
    assert str(error) == "This application is not accepting registrations yet."


def test_other_forbidden_responses_are_not_registration_closed() -> None:
    client, _ = _recording_client({"detail": "Nope."}, 403)
    with client, pytest.raises(LokSTEPError) as caught:
        client.registration.register(email="a@example.com", password="x")
    assert not isinstance(caught.value, RegistrationClosedError)


def test_application_audit_logs_use_configured_app() -> None:
    calls: list[httpx2.Request] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        calls.append(request)
        return _json({"count": 0, "results": []})

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        access_token="jwt-token",
        retries=0,
        transport=httpx2.MockTransport(handler),
    ) as lokstep:
        lokstep.audit.for_app()
    assert calls[0].url.path == f"/api/v1/apps/{APP_ID}/audit-logs/"
    assert calls[0].headers["authorization"] == "Bearer jwt-token"


def test_grant_application_role_by_email() -> None:
    calls: list[httpx2.Request] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        calls.append(request)
        return _json({"message": "Access granted or invitation sent."}, status=202)

    with LokSTEP(
        APP_ID,
        base_url="https://api.example.com",
        access_token="jwt-token",
        retries=0,
        transport=httpx2.MockTransport(handler),
    ) as lokstep:
        lokstep.app_members.grant(email="dev@example.com", role="developer")
    assert calls[0].url.path == f"/api/v1/apps/{APP_ID}/members/"
    assert json.loads(calls[0].content) == {"email": "dev@example.com", "role": "developer"}
