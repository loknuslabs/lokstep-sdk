import { createApiClient, type ApiClient } from "./client/create-api";
import { resolveConfig, type LokSTEPOptions } from "./core/config";
import { LokSTEPError, RegistrationClosedError } from "./core/errors";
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
} from "./modules/resources";

export { LokSTEPError, RegistrationClosedError };
export type { LokSTEPOptions };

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
  readonly raw: ApiClient;

  constructor(options: LokSTEPOptions) {
    const config = resolveConfig(options);
    const client = createApiClient(config);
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
    this.raw = client;
  }
}
