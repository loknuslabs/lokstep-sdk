import { createApiClient, type ApiClient } from "./client/create-api";
import { resolveConfig, type LokSTEPOptions, type ResolvedConfig } from "./core/config";
import { LokSTEPError, RegistrationClosedError } from "./core/errors";
import {
  PortalModule,
  type PortalBeta,
  type PortalCheckout,
  type PortalCustomer,
  type PortalDownload,
  type PortalLicense,
  type PortalOptions,
  type PortalPage,
  type PortalPageOptions,
  type PortalPayment,
  type PortalShop,
  type PortalStorage,
  type PortalTerms,
} from "./modules/portal";
import {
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
  VersionsModule,
  type Release,
  type ReleaseNotesResult,
  type VersionCheckResult,
} from "./modules/resources";

export { LokSTEPError, RegistrationClosedError };
export type {
  LokSTEPOptions,
  PortalBeta,
  PortalCheckout,
  PortalCustomer,
  PortalDownload,
  PortalLicense,
  PortalModule,
  PortalOptions,
  PortalPage,
  PortalPageOptions,
  PortalPayment,
  PortalShop,
  PortalStorage,
  PortalTerms,
  Release,
  ReleaseNotesResult,
  VersionCheckResult,
};

export class LokSTEP {
  readonly public: PublicNamespace;
  readonly registration: RegistrationModule;
  readonly licensing: LicensingModule;
  readonly builds: BuildsModule;
  readonly payments: PaymentsModule;
  readonly beta: BetaModule;
  readonly feedback: FeedbackModule;
  readonly analytics: AnalyticsModule;
  readonly audit: AuditModule;
  readonly appMembers: AppMembersModule;
  readonly versions: VersionsModule;
  readonly raw: ApiClient;
  private readonly config: ResolvedConfig;

  constructor(options: LokSTEPOptions) {
    const config = resolveConfig(options);
    const client = createApiClient(config);
    this.config = config;
    const ctx = { config, client };
    this.public = new PublicNamespace(ctx);
    this.registration = new RegistrationModule(ctx);
    this.licensing = new LicensingModule(ctx);
    this.builds = new BuildsModule(ctx);
    this.payments = new PaymentsModule(ctx);
    this.beta = new BetaModule(ctx);
    this.feedback = new FeedbackModule(ctx);
    this.analytics = new AnalyticsModule(ctx);
    this.audit = new AuditModule(ctx);
    this.appMembers = new AppMembersModule(ctx);
    this.versions = new VersionsModule(ctx);
    this.raw = client;
  }

  /** The customer portal of one app, for the app's own site. */
  portal(options: PortalOptions): PortalModule {
    return new PortalModule(this.config, options);
  }
}
