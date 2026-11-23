"""Handwritten LokSTEP client over the generated OpenAPI client."""

from __future__ import annotations

from types import TracebackType

import httpx2

from lokstep.config import LokSTEPConfig
from lokstep.generated.client import AuthenticatedClient
from lokstep.modules import (
    AnalyticsModule,
    AppMembersModule,
    AuditModule,
    BetaModule,
    BuildsModule,
    FeedbackModule,
    LicensingModule,
    PaymentsModule,
    PublicNamespace,
    RegistrationModule,
)
from lokstep.transport import build_http_client


class LokSTEP:
    """LokSTEP SDK entry point."""

    def __init__(
        self,
        application_id: str,
        *,
        base_url: str = "https://api.lokstep.com",
        api_key: str | None = None,
        access_token: str | None = None,
        timeout: int = 10_000,
        debug: bool = False,
        retries: int = 2,
        cache: bool = False,
        retry_base_delay_ms: int = 200,
        http_client: httpx2.Client | None = None,
        transport: httpx2.BaseTransport | None = None,
        logger: object | None = None,
    ) -> None:
        self.config = LokSTEPConfig(
            base_url=base_url,
            application_id=application_id,
            api_key=api_key,
            access_token=access_token,
            timeout=timeout,
            debug=debug,
            retries=retries,
            cache=cache,
            retry_base_delay_ms=retry_base_delay_ms,
            http_client=http_client,
            transport=transport,
            logger=logger,
        )
        http = build_http_client(self.config)
        # The generated client types every operation as authenticated because the
        # OpenAPI document has no security schemes. The placeholder token is never
        # sent: SdkTransport owns the Authorization header.
        self.raw = AuthenticatedClient(
            base_url=self.config.base_url,
            token="",
            timeout=httpx2.Timeout(self.config.timeout / 1000),
        )
        self.raw.set_httpx_client(http)
        self.public = PublicNamespace(self.raw, self.config)
        self.registration = RegistrationModule(self.raw, self.config)
        self.licensing = LicensingModule(self.raw, self.config)
        self.builds = BuildsModule(self.raw, self.config)
        self.payments = PaymentsModule(self.raw, self.config)
        self.beta = BetaModule(self.raw, self.config)
        self.feedback = FeedbackModule(self.raw, self.config)
        self.analytics = AnalyticsModule(self.raw, self.config)
        self.audit = AuditModule(self.raw, self.config)
        self.app_members = AppMembersModule(self.raw, self.config)

    def close(self) -> None:
        self.raw.get_httpx_client().close()

    def __enter__(self) -> LokSTEP:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()
