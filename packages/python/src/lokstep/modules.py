"""SDK modules. Each method delegates to a generated OpenAPI operation."""

from __future__ import annotations

import datetime
from uuid import UUID

from lokstep.config import LokSTEPConfig
from lokstep.errors import LokSTEPError, unsupported
from lokstep.generated.api.app_members import (
    v1_apps_members_bulk_create,
    v1_apps_members_create,
    v1_apps_members_destroy,
    v1_apps_members_list,
    v1_apps_members_partial_update,
)
from lokstep.generated.api.applications import (
    v1_public_apps_list,
    v1_public_apps_registration_retrieve,
    v1_public_apps_retrieve,
)
from lokstep.generated.api.audit import (
    v1_admin_audit_logs_list,
    v1_apps_audit_logs_events_retrieve,
    v1_apps_audit_logs_list,
    v1_organizations_audit_logs_list,
)
from lokstep.generated.api.beta_program import v1_beta_programs_list
from lokstep.generated.api.builds import (
    v1_builds_list,
    v1_builds_release_notes_partial_update,
    v1_public_builds_list,
    v1_public_builds_retrieve,
)
from lokstep.generated.api.discover_blog_post import (
    v1_public_discover_blog_categories_list,
    v1_public_discover_blog_posts_list,
    v1_public_discover_blog_posts_retrieve,
)
from lokstep.generated.api.discover_faq import (
    v1_public_discover_faq_categories_list,
    v1_public_discover_faqs_list,
    v1_public_discover_faqs_retrieve,
)
from lokstep.generated.api.discover_newsletter import (
    v1_public_discover_newsletters_list,
    v1_public_discover_newsletters_retrieve,
)
from lokstep.generated.api.discover_testimonial import (
    v1_public_discover_testimonials_list,
    v1_public_discover_testimonials_retrieve,
)
from lokstep.generated.api.feedback_item import v1_feedback_items_list
from lokstep.generated.api.license_key import (
    v1_apps_license_rules_partial_update,
    v1_apps_license_rules_retrieve,
    v1_licenses_bulk_create,
    v1_licenses_claim_create,
    v1_licenses_create,
    v1_licenses_list,
    v1_licenses_trial_create,
)
from lokstep.generated.api.payments import v1_payments_list
from lokstep.generated.api.statistics import v1_admin_organizations_statistics_retrieve
from lokstep.generated.api.user import v1_user_entitlements_retrieve, v1_user_register_create
from lokstep.generated.client import AuthenticatedClient
from lokstep.generated.models.app_member_bulk_create_request import AppMemberBulkCreateRequest
from lokstep.generated.models.app_member_create_request import AppMemberCreateRequest
from lokstep.generated.models.license_bulk_issue_request import LicenseBulkIssueRequest
from lokstep.generated.models.license_claim_request import LicenseClaimRequest
from lokstep.generated.models.license_key_request import LicenseKeyRequest
from lokstep.generated.models.license_trial_request import LicenseTrialRequest
from lokstep.generated.models.patched_app_member_update_request import PatchedAppMemberUpdateRequest
from lokstep.generated.models.patched_build_release_notes_update_request import (
    PatchedBuildReleaseNotesUpdateRequest,
)
from lokstep.generated.models.patched_license_rules_request import PatchedLicenseRulesRequest
from lokstep.generated.models.register_user_request import RegisterUserRequest
from lokstep.generated.models.role_8_ea_enum import Role8EaEnum
from lokstep.generated.models.status_e75_enum import StatusE75Enum
from lokstep.generated.types import UNSET, Unset


def _optional_int(value: int | None) -> int | Unset:
    return UNSET if value is None else value


def _optional_str(value: str | None) -> str | Unset:
    return UNSET if value is None else value


def _parsed(response: object):
    parsed = getattr(response, "parsed", None)
    status = getattr(response, "status_code", None)
    if parsed is None and status not in {204, None}:
        raise LokSTEPError(
            "The API returned an empty response.", status=int(status) if status else None
        )
    return parsed


class _Resource:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig, list_fn, get_fn) -> None:
        self._client = client
        self._config = config
        self._list = list_fn
        self._get = get_fn

    def list(self, *, app: str | None = None, page: int | None = None):
        return _parsed(
            self._list.sync_detailed(
                client=self._client,
                app=app or self._config.application_id,
                page=_optional_int(page),
            )
        )

    def get(self, resource_id: str, *, app: str | None = None):
        return _parsed(
            self._get.sync_detailed(
                UUID(resource_id),
                client=self._client,
                app=app or self._config.application_id,
            )
        )


class _CategorizedResource(_Resource):
    """Blog posts and FAQs, which can be grouped into categories."""

    def __init__(
        self,
        client: AuthenticatedClient,
        config: LokSTEPConfig,
        list_fn,
        get_fn,
        categories_fn,
    ) -> None:
        super().__init__(client, config, list_fn, get_fn)
        self._categories = categories_fn

    def list(self, *, app: str | None = None, page: int | None = None, category: str | None = None):
        return _parsed(
            self._list.sync_detailed(
                client=self._client,
                app=app or self._config.application_id,
                category=UUID(category) if category else UNSET,
                page=_optional_int(page),
            )
        )

    def categories(self, *, app: str | None = None, page: int | None = None):
        """The categories with at least one published entry, in their order. Needs API 1.13.0."""
        return _parsed(
            self._categories.sync_detailed(
                client=self._client,
                app=app or self._config.application_id,
                page=_optional_int(page),
            )
        )


class PublicBuilds:
    """Stable builds of a public app.

    With ``latest`` set, one build per component and platform (the download list).
    Otherwise the whole release history, newest first, including release notes.
    """

    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig, *, latest: bool) -> None:
        self._client = client
        self._config = config
        self._latest = latest

    def list(
        self,
        *,
        app: str | None = None,
        component: str | None = None,
        platform: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ):
        return _parsed(
            v1_public_builds_list.sync_detailed(
                client=self._client,
                app=app or self._config.application_id,
                component=_optional_str(component),
                platform=_optional_str(platform),
                latest=True if self._latest else UNSET,
                page=_optional_int(page),
                page_size=_optional_int(page_size),
            )
        )

    def get(self, build_id: str, *, app: str | None = None):
        return _parsed(
            v1_public_builds_retrieve.sync_detailed(
                UUID(build_id),
                client=self._client,
                app=app or self._config.application_id,
            )
        )


class UnsupportedResource:
    def __init__(self, name: str) -> None:
        self._name = name

    def list(self, **_kwargs: object):
        raise unsupported(self._name)

    def get(self, *_args: object, **_kwargs: object):
        raise unsupported(self._name)


class PublicNamespace:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.testimonials = _Resource(
            client,
            config,
            v1_public_discover_testimonials_list,
            v1_public_discover_testimonials_retrieve,
        )
        self.blog = _CategorizedResource(
            client,
            config,
            v1_public_discover_blog_posts_list,
            v1_public_discover_blog_posts_retrieve,
            v1_public_discover_blog_categories_list,
        )
        self.faq = _CategorizedResource(
            client,
            config,
            v1_public_discover_faqs_list,
            v1_public_discover_faqs_retrieve,
            v1_public_discover_faq_categories_list,
        )
        self.newsletters = _Resource(
            client,
            config,
            v1_public_discover_newsletters_list,
            v1_public_discover_newsletters_retrieve,
        )
        self.products = Products(client)
        self.pricing = UnsupportedResource("pricing")
        self.features = UnsupportedResource("features")
        self.changelog = PublicBuilds(client, config, latest=False)
        self.announcements = UnsupportedResource("announcements")
        self.downloads = PublicBuilds(client, config, latest=True)


class Products:
    def __init__(self, client: AuthenticatedClient) -> None:
        self._client = client

    def list(self, *, page: int | None = None, search: str | None = None):
        return _parsed(
            v1_public_apps_list.sync_detailed(
                client=self._client,
                page=_optional_int(page),
                search=_optional_str(search),
            )
        )

    def get(self, org_slug: str, app_slug: str):
        return _parsed(
            v1_public_apps_retrieve.sync_detailed(org_slug, app_slug, client=self._client)
        )


class RegistrationModule:
    """Per-application registration.

    The application administrator decides whether registration is closed (``private``),
    invite-only (``beta``) or open (``public``) from LokSTEP, so an application never needs a
    code change to open up. Registration is always sent anonymously, scoped to the configured
    ``application_id``. The mode only protects flows that declare the application, so
    applications that need hard enforcement should also check access on their side.
    """

    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.raw = client
        self._config = config

    def status(self, *, app: str | None = None):
        """Whether and how people can register. Call this first to hide or replace a signup form."""
        return _parsed(
            v1_public_apps_registration_retrieve.sync_detailed(
                UUID(app or self._config.application_id), client=self.raw
            )
        )

    def register(
        self,
        *,
        email: str,
        password: str,
        first_name: str | None = None,
        last_name: str | None = None,
        invitation_token: str | None = None,
        app: str | None = None,
    ):
        """Register a user for the configured application.

        A private application raises ``RegistrationClosedError``. A beta application only registers
        callers who pass the ``invitation_token`` from their invitation email. Every other beta
        caller receives the same acknowledgement as a success, so check ``status()`` first to tell
        users the beta is invite-only.
        """
        body = RegisterUserRequest(
            email=email,
            password=password,
            first_name=_optional_str(first_name),
            last_name=_optional_str(last_name),
            app=UUID(app or self._config.application_id),
            invitation_token=_optional_str(invitation_token or None),
        )
        return _parsed(v1_user_register_create.sync_detailed(client=self.raw, body=body))


class LicensingModule:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.raw = client
        self._config = config

    def list(
        self, *, app: str | None = None, organization: str | None = None, page: int | None = None
    ):
        return _parsed(
            v1_licenses_list.sync_detailed(
                client=self.raw,
                app=_optional_str(app),
                organization=_optional_str(organization),
                page=_optional_int(page),
            )
        )

    def issue(
        self,
        *,
        app: str | None = None,
        user: int | None = None,
        recipient_email: str | None = None,
        license_type: str | None = None,
        note: str | None = None,
        max_activations: int | None = None,
        expires_at: datetime.datetime | None = None,
    ):
        """Create one license without a payment. Needs ``user`` or ``recipient_email``."""
        body = LicenseKeyRequest(
            app=UUID(app or self._config.application_id),
            user=UNSET if user is None else user,
            recipient_email=_optional_str(recipient_email),
            license_type=UNSET if license_type is None else license_type,  # type: ignore[arg-type]
            note=_optional_str(note),
            max_activations=UNSET if max_activations is None else max_activations,
            expires_at=UNSET if expires_at is None else expires_at,
        )
        return _parsed(v1_licenses_create.sync_detailed(client=self.raw, body=body))

    def issue_bulk(
        self,
        *,
        app: str | None = None,
        recipients: list[str] | None = None,
        count: int | None = None,
        license_type: str = "beta",
        expires_at: datetime.datetime | None = None,
        max_activations: int | None = None,
        note: str | None = None,
        send_email: bool = True,
    ):
        """Issue many licenses without a payment (``recipients`` or ``count`` unassigned)."""
        body = LicenseBulkIssueRequest(
            app=UUID(app or self._config.application_id),
            license_type=license_type,  # type: ignore[arg-type]
            recipients=UNSET if recipients is None else recipients,
            count=_optional_int(count),
            expires_at=UNSET if expires_at is None else expires_at,
            max_activations=UNSET if max_activations is None else max_activations,
            note=_optional_str(note),
            send_email=send_email,
        )
        return _parsed(v1_licenses_bulk_create.sync_detailed(client=self.raw, body=body))

    def claim(self, key: str):
        """Attach a key that was issued to your email address before you had an account."""
        return _parsed(
            v1_licenses_claim_create.sync_detailed(
                client=self.raw, body=LicenseClaimRequest(key=key)
            )
        )

    def start_trial(self, *, app: str | None = None):
        """Start the self-service free trial of an app."""
        body = LicenseTrialRequest(app=UUID(app or self._config.application_id))
        return _parsed(v1_licenses_trial_create.sync_detailed(client=self.raw, body=body))

    def get_rules(self, *, app: str | None = None):
        """Read the license rules, including free-trial settings, of an app."""
        return _parsed(
            v1_apps_license_rules_retrieve.sync_detailed(
                UUID(app or self._config.application_id), client=self.raw
            )
        )

    def update_rules(
        self,
        *,
        app: str | None = None,
        allow_free_trial: bool | None = None,
        trial_days: int | None = None,
        is_active: bool | None = None,
    ):
        body = PatchedLicenseRulesRequest(
            allow_free_trial=UNSET if allow_free_trial is None else allow_free_trial,
            trial_days=_optional_int(trial_days),
            is_active=UNSET if is_active is None else is_active,
        )
        return _parsed(
            v1_apps_license_rules_partial_update.sync_detailed(
                UUID(app or self._config.application_id), client=self.raw, body=body
            )
        )


class BuildsModule:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.raw = client
        self._config = config

    def update_release_notes(
        self,
        *,
        version_number: str,
        component: str,
        release_notes: str,
        app: str | None = None,
        track: str | None = None,
    ):
        """Replace the release notes of every platform build of one version and component."""
        body = PatchedBuildReleaseNotesUpdateRequest(
            app=UUID(app or self._config.application_id),
            version_number=version_number,
            component=component,  # type: ignore[arg-type]
            release_notes=release_notes,
            track=UNSET if track is None else track,  # type: ignore[arg-type]
        )
        return _parsed(
            v1_builds_release_notes_partial_update.sync_detailed(client=self.raw, body=body)
        )

    def list(
        self, *, app: str | None = None, organization: str | None = None, page: int | None = None
    ):
        return _parsed(
            v1_builds_list.sync_detailed(
                client=self.raw,
                app=_optional_str(app),
                organization=_optional_str(organization),
                page=_optional_int(page),
            )
        )


class PaymentsModule:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.raw = client
        self._config = config

    def list(
        self,
        *,
        app: str | None = None,
        organization: str | None = None,
        page: int | None = None,
        payment_status: str | None = None,
    ):
        return _parsed(
            v1_payments_list.sync_detailed(
                client=self.raw,
                app=_optional_str(app),
                organization=_optional_str(organization),
                page=_optional_int(page),
                payment_status=_optional_str(payment_status),
            )
        )


class BetaModule:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.raw = client
        self._config = config

    def list(
        self, *, app: str | None = None, organization: str | None = None, page: int | None = None
    ):
        return _parsed(
            v1_beta_programs_list.sync_detailed(
                client=self.raw,
                app=_optional_str(app),
                organization=_optional_str(organization),
                page=_optional_int(page),
            )
        )


class FeedbackModule:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.raw = client
        self._config = config

    def list(self, *, page: int | None = None):
        return _parsed(
            v1_feedback_items_list.sync_detailed(client=self.raw, page=_optional_int(page))
        )


class AnalyticsModule:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.raw = client
        self._config = config

    def organization(self, organization_id: str):
        return _parsed(
            v1_admin_organizations_statistics_retrieve.sync_detailed(
                UUID(organization_id), client=self.raw
            )
        )


class AuditModule:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.raw = client
        self._config = config

    def for_app(self, *, app: str | None = None, page: int | None = None):
        return _parsed(
            v1_apps_audit_logs_list.sync_detailed(
                UUID(app or self._config.application_id),
                client=self.raw,
                page=_optional_int(page),
            )
        )

    def events(self, *, app: str | None = None):
        return _parsed(
            v1_apps_audit_logs_events_retrieve.sync_detailed(
                UUID(app or self._config.application_id), client=self.raw
            )
        )

    def for_organization(self, organization_id: str, *, page: int | None = None):
        return _parsed(
            v1_organizations_audit_logs_list.sync_detailed(
                UUID(organization_id), client=self.raw, page=_optional_int(page)
            )
        )

    def platform(self, *, page: int | None = None):
        return _parsed(
            v1_admin_audit_logs_list.sync_detailed(client=self.raw, page=_optional_int(page))
        )


class AppMembersModule:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.raw = client
        self._config = config

    def _app(self, app: str | None) -> UUID:
        return UUID(app or self._config.application_id)

    def list(self, *, app: str | None = None, page: int | None = None):
        return _parsed(
            v1_apps_members_list.sync_detailed(
                self._app(app), client=self.raw, page=_optional_int(page)
            )
        )

    def grant(self, *, email: str, role: Role8EaEnum, app: str | None = None):
        return _parsed(
            v1_apps_members_create.sync_detailed(
                self._app(app),
                client=self.raw,
                body=AppMemberCreateRequest(email=email, role=role),
            )
        )

    def bulk_grant(self, *, emails: list[str], role: Role8EaEnum, app: str | None = None):
        return _parsed(
            v1_apps_members_bulk_create.sync_detailed(
                self._app(app),
                client=self.raw,
                body=AppMemberBulkCreateRequest(emails=emails, role=role),
            )
        )

    def update(
        self,
        member_id: str,
        *,
        role: Role8EaEnum | None = None,
        status: StatusE75Enum | None = None,
        app: str | None = None,
    ):
        return _parsed(
            v1_apps_members_partial_update.sync_detailed(
                self._app(app),
                UUID(member_id),
                client=self.raw,
                body=PatchedAppMemberUpdateRequest(
                    role=role if role is not None else UNSET,
                    status=status if status is not None else UNSET,
                ),
            )
        )

    def remove(self, member_id: str, *, app: str | None = None):
        return _parsed(
            v1_apps_members_destroy.sync_detailed(self._app(app), UUID(member_id), client=self.raw)
        )

    def entitlements(self, *, organization: str | None = None, app: str | None = None):
        return _parsed(
            v1_user_entitlements_retrieve.sync_detailed(
                client=self.raw,
                organization=UUID(organization) if organization else UNSET,
                app=UUID(app) if app else UNSET,
            )
        )
