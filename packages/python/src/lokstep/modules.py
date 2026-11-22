"""SDK modules. Each method delegates to a generated OpenAPI operation."""

from __future__ import annotations

from uuid import UUID

from lokstep.config import LokSTEPConfig
from lokstep.errors import LokSTEPError, unsupported
from lokstep.generated.api.applications import v1_public_apps_list, v1_public_apps_retrieve
from lokstep.generated.api.beta_program import v1_beta_programs_list
from lokstep.generated.api.builds import v1_builds_list
from lokstep.generated.api.discover_blog_post import (
    v1_public_discover_blog_posts_list,
    v1_public_discover_blog_posts_retrieve,
)
from lokstep.generated.api.discover_faq import (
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
from lokstep.generated.api.license_ import v1_license_validate_partial_update
from lokstep.generated.api.license_key import v1_licenses_list
from lokstep.generated.api.payments import v1_payments_list
from lokstep.generated.api.statistics import v1_admin_organizations_statistics_retrieve
from lokstep.generated.client import AuthenticatedClient
from lokstep.generated.models.patched_license_key_and_checksum_validate_request import (
    PatchedLicenseKeyAndChecksumValidateRequest,
)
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
        self.blog = _Resource(
            client,
            config,
            v1_public_discover_blog_posts_list,
            v1_public_discover_blog_posts_retrieve,
        )
        self.faq = _Resource(
            client, config, v1_public_discover_faqs_list, v1_public_discover_faqs_retrieve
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
        self.changelog = UnsupportedResource("changelog")
        self.announcements = UnsupportedResource("announcements")
        self.downloads = UnsupportedResource("downloads")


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

    def validate(
        self,
        *,
        license_key: str | None = None,
        machine_id: str | None = None,
        build_checksum: str | None = None,
    ):
        body = PatchedLicenseKeyAndChecksumValidateRequest(
            license_key=UNSET if license_key is None else license_key,
            machine_id=UNSET if machine_id is None else machine_id,
            build_checksum=UNSET if build_checksum is None else build_checksum,
        )
        return _parsed(v1_license_validate_partial_update.sync_detailed(client=self.raw, body=body))


class BuildsModule:
    def __init__(self, client: AuthenticatedClient, config: LokSTEPConfig) -> None:
        self.raw = client
        self._config = config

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
