"""Parse real API responses with the generated client. See openapi/examples/README.md."""

from __future__ import annotations

import json
from pathlib import Path
from uuid import UUID

import httpx2

from lokstep import LokSTEP
from lokstep.generated.api.beta_feedback import v1_beta_tester_feedback_create
from lokstep.generated.api.discover_testimonial import v1_my_discover_testimonials_create
from lokstep.generated.api.feature_request import v1_feature_requests_create
from lokstep.generated.api.feedback_item import v1_feedback_items_create
from lokstep.generated.api.support_ticket import v1_support_tickets_create
from lokstep.generated.models import (
    BetaFeedbackRequest,
    FeatureRequestRequest,
    FeedbackItemRequest,
    SupportTicketRequest,
    TestimonialRequest,
)

APP_ID = UUID("11111111-1111-1111-1111-111111111111")
EXAMPLES = Path(__file__).resolve().parents[3] / "openapi" / "examples"


def _client(name: str, status: int, calls: list[httpx2.Request]) -> LokSTEP:
    body = json.loads((EXAMPLES / f"{name}.json").read_text(encoding="utf-8"))

    def handler(request: httpx2.Request) -> httpx2.Response:
        calls.append(request)
        return httpx2.Response(status, json=body)

    return LokSTEP(
        str(APP_ID),
        base_url="https://api.example.com",
        access_token="jwt",
        retries=0,
        transport=httpx2.MockTransport(handler),
    )


def test_feature_request_sends_the_app_and_returns_the_created_object() -> None:
    calls: list[httpx2.Request] = []
    with _client("feature_request_created", 201, calls) as lokstep:
        created = v1_feature_requests_create.sync(
            client=lokstep.raw,
            body=FeatureRequestRequest(title="Dark mode", description="Please", app=APP_ID),
        )
    assert json.loads(calls[0].content)["app"] == str(APP_ID)
    assert created.title == "Dark mode support"
    assert created.user.first_name == "Tess"
    assert created.tags[0].name == "ui"


def test_problem_report_returns_the_created_object() -> None:
    with _client("beta_feedback_created", 201, []) as lokstep:
        created = v1_beta_tester_feedback_create.sync(
            client=lokstep.raw,
            body=BetaFeedbackRequest(title="Glitch", description="Toggle", beta_program=APP_ID),
        )
    assert created.title == "UI glitch on settings page"
    assert created.build["version_number"] == "1.0.0"


def test_other_submissions_return_the_created_object() -> None:
    with _client("feedback_item_created", 201, []) as lokstep:
        item = v1_feedback_items_create.sync(
            client=lokstep.raw, body=FeedbackItemRequest(title="Shortcuts", description="Please")
        )
    assert item.user.first_name == "Tess"
    with _client("support_ticket_created", 201, []) as lokstep:
        ticket = v1_support_tickets_create.sync(
            client=lokstep.raw,
            body=SupportTicketRequest(user=1, title="Login", description="Broken", app=APP_ID),
        )
    assert ticket.build["version_number"] == "1.0.0"
    with _client("review_created", 201, []) as lokstep:
        review = v1_my_discover_testimonials_create.sync(
            client=lokstep.raw,
            app=str(APP_ID),
            body=TestimonialRequest(app=APP_ID, title="Great", content="Works"),
        )
    assert review.user.first_name == "Tess"


def test_release_notes_and_feedback_lists() -> None:
    with _client("public_build_list", 200, []) as lokstep:
        assert lokstep.public.changelog.list().results[0].release_notes == "Test release notes"
    with _client("feedback_item_list", 200, []) as lokstep:
        assert lokstep.feedback.list().results[0].title == "Add keyboard shortcuts"
