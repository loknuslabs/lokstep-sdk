import type { ApiClient } from "../client/create-api";
import type { ResolvedConfig } from "../core/config";
import { LokSTEPError, unsupported } from "../core/errors";
import { linkSignals } from "../core/signals";
import type { components } from "../generated/schema";

export interface SdkContext {
  config: ResolvedConfig;
  client: ApiClient;
}

function definedQuery<T extends Record<string, string | number | undefined>>(query: T) {
  return Object.fromEntries(Object.entries(query).filter(([, value]) => value !== undefined)) as {
    [K in keyof T]?: Exclude<T[K], undefined>;
  };
}

async function dataOf<T>(result: { data?: T }): Promise<T> {
  if (result.data === undefined) {
    throw new LokSTEPError({ message: "The API returned an empty response.", retryable: false });
  }
  return result.data;
}

export class ResourceList {
  constructor(
    private readonly ctx: SdkContext,
    private readonly path: "/api/v1/public/discover/testimonials/" | "/api/v1/public/discover/newsletters/",
    private readonly itemPath: "/api/v1/public/discover/testimonials/{id}/" | "/api/v1/public/discover/newsletters/{id}/",
  ) {}

  async list(params?: { app?: string; page?: number }) {
    const query: { app: string; page?: number } = {
      app: params?.app ?? this.ctx.config.applicationId,
    };
    if (params?.page !== undefined) {
      query.page = params.page;
    }
    return dataOf(
      await this.ctx.client.GET(this.path, {
        params: { query },
      }),
    );
  }

  async get(id: string, params?: { app?: string }) {
    const app = params?.app ?? this.ctx.config.applicationId;
    return dataOf(
      await this.ctx.client.GET(this.itemPath, {
        params: { path: { id }, query: { app } },
      }),
    );
  }
}

/** Blog posts and FAQs, which can be grouped into categories. */
export class CategorizedList {
  constructor(
    private readonly ctx: SdkContext,
    private readonly kind: "blog" | "faq",
  ) {}

  async list(params?: { app?: string; page?: number; category?: string }) {
    const query = { ...params, app: params?.app ?? this.ctx.config.applicationId };
    return this.kind === "blog"
      ? dataOf(await this.ctx.client.GET("/api/v1/public/discover/blog-posts/", { params: { query } }))
      : dataOf(await this.ctx.client.GET("/api/v1/public/discover/faqs/", { params: { query } }));
  }

  async get(id: string, params?: { app?: string }) {
    const query = { app: params?.app ?? this.ctx.config.applicationId };
    return this.kind === "blog"
      ? dataOf(await this.ctx.client.GET("/api/v1/public/discover/blog-posts/{id}/", { params: { path: { id }, query } }))
      : dataOf(await this.ctx.client.GET("/api/v1/public/discover/faqs/{id}/", { params: { path: { id }, query } }));
  }

  /** The categories with at least one published entry, in their order. Needs LokSTEP API 1.13.0. */
  async categories(params?: { app?: string; page?: number }) {
    const query = { ...params, app: params?.app ?? this.ctx.config.applicationId };
    return this.kind === "blog"
      ? dataOf(await this.ctx.client.GET("/api/v1/public/discover/blog-categories/", { params: { query } }))
      : dataOf(await this.ctx.client.GET("/api/v1/public/discover/faq-categories/", { params: { query } }));
  }
}

export class Products {
  constructor(private readonly ctx: SdkContext) {}

  async list(params?: { page?: number; search?: string }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/public/apps/", {
        params: { query: definedQuery({ page: params?.page, search: params?.search }) },
      }),
    );
  }

  async get(orgSlug: string, appSlug: string) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/public/apps/{org_slug}/{app_slug}/", {
        params: { path: { org_slug: orgSlug, app_slug: appSlug } },
      }),
    );
  }
}

export type PublicBuildParams = {
  app?: string;
  component?: string;
  platform?: string;
  page?: number;
  pageSize?: number;
};

/**
 * Stable builds of a public app. `latest` keeps one build per component and platform (the download list). Without it
 * the whole release history is returned, newest first, with release notes.
 */
export class PublicBuilds {
  constructor(
    private readonly ctx: SdkContext,
    private readonly latest: boolean,
  ) {}

  async list(params?: PublicBuildParams) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/public/builds/", {
        params: {
          query: {
            app: params?.app ?? this.ctx.config.applicationId,
            ...definedQuery({
              component: params?.component,
              platform: params?.platform,
              page: params?.page,
              page_size: params?.pageSize,
            }),
            ...(this.latest ? { latest: true } : {}),
          },
        },
      }),
    );
  }

  async get(id: string, params?: { app?: string }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/public/builds/{id}/", {
        params: { path: { id }, query: { app: params?.app ?? this.ctx.config.applicationId } },
      }),
    );
  }
}

export class UnsupportedResource {
  constructor(private readonly name: string) {}

  list(): Promise<never> {
    return Promise.reject(unsupported(this.name));
  }

  get(): Promise<never> {
    return Promise.reject(unsupported(this.name));
  }
}

export class PublicNamespace {
  readonly testimonials: ResourceList;
  readonly pricing: UnsupportedResource;
  readonly products: Products;
  readonly features: UnsupportedResource;
  readonly blog: CategorizedList;
  readonly faq: CategorizedList;
  readonly changelog: PublicBuilds;
  readonly announcements: UnsupportedResource;
  readonly downloads: PublicBuilds;
  readonly newsletters: ResourceList;

  constructor(private readonly ctx: SdkContext) {
    this.testimonials = new ResourceList(
      ctx,
      "/api/v1/public/discover/testimonials/",
      "/api/v1/public/discover/testimonials/{id}/",
    );
    this.blog = new CategorizedList(ctx, "blog");
    this.faq = new CategorizedList(ctx, "faq");
    this.newsletters = new ResourceList(
      ctx,
      "/api/v1/public/discover/newsletters/",
      "/api/v1/public/discover/newsletters/{id}/",
    );
    this.products = new Products(ctx);
    this.pricing = new UnsupportedResource("pricing");
    this.features = new UnsupportedResource("features");
    this.changelog = new PublicBuilds(ctx, false);
    this.announcements = new UnsupportedResource("announcements");
    this.downloads = new PublicBuilds(ctx, true);
  }

  /**
   * The app's own terms and privacy policy, for the links on its site. Null while it has none. Needs LokSTEP API 1.11.0:
   * an older one answers with LokSTEP's own.
   */
  async terms() {
    const query = { app: this.ctx.config.applicationId };
    const { current } = await dataOf(await this.ctx.client.GET("/api/v1/public/terms/", { params: { query } }));
    return current;
  }
}

export type LicenseBulkIssueBody = Omit<
  components["schemas"]["LicenseBulkIssueRequest"],
  "license_type" | "send_email"
> & {
  license_type?: components["schemas"]["LicenseBulkIssueRequest"]["license_type"];
  send_email?: boolean;
};

export type RegisterBody = {
  email: string;
  password: string;
  first_name?: string;
  last_name?: string;
  /** Beta invitation token from the invitation email. Required when the application is in beta mode. */
  invitationToken?: string;
};

/**
 * Per-application registration. The application administrator decides whether registration is closed (`private`),
 * invite-only (`beta`) or open (`public`) from LokSTEP, so an application never needs a code change to open up.
 *
 * Registration is always sent anonymously, scoped to the configured `applicationId`. The mode only protects flows
 * that declare the application, so applications that need hard enforcement should also check access on their side.
 */
export class RegistrationModule {
  constructor(private readonly ctx: SdkContext) {}

  get raw(): ApiClient {
    return this.ctx.client;
  }

  /** Whether and how people can register. Call this first to hide or replace a signup form. */
  async status(app?: string) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/public/apps/{app_id}/registration/", {
        params: { path: { app_id: app ?? this.ctx.config.applicationId } },
      }),
    );
  }

  /**
   * Register a user for the configured application.
   *
   * A private application throws `RegistrationClosedError`. A beta application only registers callers who pass the
   * `invitationToken` from their invitation email. Every other beta caller receives the same acknowledgement as a
   * success, so check `status()` first to tell users the beta is invite-only.
   */
  async register(body: RegisterBody, params?: { app?: string }) {
    const { invitationToken, ...rest } = body;
    return dataOf(
      await this.ctx.client.POST("/api/v1/user/register/", {
        body: {
          ...rest,
          app: params?.app ?? this.ctx.config.applicationId,
          ...(invitationToken ? { invitation_token: invitationToken } : {}),
        },
      }),
    );
  }
}

export class LicensingModule {
  constructor(private readonly ctx: SdkContext) {}

  get raw(): ApiClient {
    return this.ctx.client;
  }

  async list(params?: { app?: string; organization?: string; page?: number }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/licenses/", {
        params: { query: definedQuery(params ?? {}) },
      }),
    );
  }

  /** Create one license without a payment. Needs `user` or `recipient_email`. Org owners and admins only. */
  async issue(body: components["schemas"]["LicenseKeyRequest"]) {
    return dataOf(await this.ctx.client.POST("/api/v1/licenses/", { body }));
  }

  /**
   * Issue many licenses without a payment, to `recipients` (emails) or as `count` unassigned keys.
   * Defaults to `beta` keys and sends email to recipients. Org owners and admins only.
   */
  async issueBulk(body: LicenseBulkIssueBody) {
    return dataOf(
      await this.ctx.client.POST("/api/v1/licenses/bulk/", {
        body: { license_type: "beta", send_email: true, ...body },
      }),
    );
  }

  /** Attach a key that was issued to your email address before you had an account. */
  async claim(key: string) {
    return dataOf(await this.ctx.client.POST("/api/v1/licenses/claim/", { body: { key } }));
  }

  /** Start the self-service free trial of an app. Rejects when the app offers none or you already hold a license. */
  async startTrial(params?: { app?: string }) {
    return dataOf(
      await this.ctx.client.POST("/api/v1/licenses/trial/", {
        body: { app: params?.app ?? this.ctx.config.applicationId },
      }),
    );
  }

  /** Read the license rules, including free-trial settings, of an app. Org owners and admins only. */
  async getRules(app?: string) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/apps/{app_id}/license-rules/", {
        params: { path: { app_id: app ?? this.ctx.config.applicationId } },
      }),
    );
  }

  async updateRules(body: components["schemas"]["PatchedLicenseRulesRequest"], app?: string) {
    return dataOf(
      await this.ctx.client.PATCH("/api/v1/apps/{app_id}/license-rules/", {
        params: { path: { app_id: app ?? this.ctx.config.applicationId } },
        body,
      }),
    );
  }
}

export class BuildsModule {
  constructor(private readonly ctx: SdkContext) {}

  get raw(): ApiClient {
    return this.ctx.client;
  }

  /**
   * Replace the release notes of every platform build of one version and component. Pass `track` to touch a single
   * track. Org owners and admins only. Returns the updated builds.
   */
  async updateReleaseNotes(params: {
    app?: string;
    versionNumber: string;
    component: components["schemas"]["ComponentEnum"];
    releaseNotes: string;
    track?: components["schemas"]["TrackEnum"];
  }) {
    return dataOf(
      await this.ctx.client.PATCH("/api/v1/builds/release-notes/", {
        body: {
          app: params.app ?? this.ctx.config.applicationId,
          version_number: params.versionNumber,
          component: params.component,
          release_notes: params.releaseNotes,
          ...(params.track ? { track: params.track } : {}),
        },
      }),
    );
  }

  async list(params?: { app?: string; organization?: string; page?: number }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/builds/", {
        params: { query: definedQuery(params ?? {}) },
      }),
    );
  }
}

export class PaymentsModule {
  constructor(private readonly ctx: SdkContext) {}

  get raw(): ApiClient {
    return this.ctx.client;
  }

  async list(params?: { app?: string; organization?: string; page?: number; payment_status?: string }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/payments/", {
        params: { query: definedQuery(params ?? {}) },
      }),
    );
  }
}

export class BetaModule {
  constructor(private readonly ctx: SdkContext) {}

  get raw(): ApiClient {
    return this.ctx.client;
  }

  async list(params?: { app?: string; organization?: string; page?: number }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/beta-programs/", {
        params: { query: definedQuery(params ?? {}) },
      }),
    );
  }
}

export class FeedbackModule {
  constructor(private readonly ctx: SdkContext) {}

  get raw(): ApiClient {
    return this.ctx.client;
  }

  async list(params?: { page?: number }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/feedback-items/", {
        params: { query: definedQuery(params ?? {}) },
      }),
    );
  }
}

export class AnalyticsModule {
  constructor(private readonly ctx: SdkContext) {}

  get raw(): ApiClient {
    return this.ctx.client;
  }

  async organization(organizationId: string) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/admin/organizations/{organization_id}/statistics/", {
        params: { path: { organization_id: organizationId } },
      }),
    );
  }
}

export class AuditModule {
  constructor(private readonly ctx: SdkContext) {}

  get raw(): ApiClient {
    return this.ctx.client;
  }

  /** Application-scope events. Defaults to the configured application. App admins only. */
  async forApp(params?: { app?: string; page?: number }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/apps/{app_id}/audit-logs/", {
        params: {
          path: { app_id: params?.app ?? this.ctx.config.applicationId },
          query: definedQuery({ page: params?.page }),
        },
      }),
    );
  }

  async events(app?: string) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/apps/{app_id}/audit-logs/events/", {
        params: { path: { app_id: app ?? this.ctx.config.applicationId } },
      }),
    );
  }

  /** Organization-scope events. Organization owners and admins only. */
  async forOrganization(organizationId: string, params?: { page?: number }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/organizations/{organization_id}/audit-logs/", {
        params: {
          path: { organization_id: organizationId },
          query: definedQuery({ page: params?.page }),
        },
      }),
    );
  }

  /** Platform-scope events. Staff only. */
  async platform(params?: { page?: number }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/admin/audit-logs/", {
        params: { query: definedQuery({ page: params?.page }) },
      }),
    );
  }
}

export class AppMembersModule {
  constructor(private readonly ctx: SdkContext) {}

  get raw(): ApiClient {
    return this.ctx.client;
  }

  async list(params?: { app?: string; page?: number }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/apps/{app_id}/members/", {
        params: {
          path: { app_id: params?.app ?? this.ctx.config.applicationId },
          query: definedQuery({ page: params?.page }),
        },
      }),
    );
  }

  /**
   * Offer a role by exact email. The person gets it when they accept the invitation. Always returns the same
   * acknowledgement, whether or not the address has an account.
   */
  async grant(body: { email: string; role: components["schemas"]["AppMemberCreateRequest"]["role"] }, app?: string) {
    return dataOf(
      await this.ctx.client.POST("/api/v1/apps/{app_id}/members/", {
        params: { path: { app_id: app ?? this.ctx.config.applicationId } },
        body,
      }),
    );
  }

  async bulkGrant(
    body: { emails: string[]; role: components["schemas"]["AppMemberBulkCreateRequest"]["role"] },
    app?: string,
  ) {
    return dataOf(
      await this.ctx.client.POST("/api/v1/apps/{app_id}/members/bulk/", {
        params: { path: { app_id: app ?? this.ctx.config.applicationId } },
        body,
      }),
    );
  }

  async update(
    id: string,
    body: components["schemas"]["PatchedAppMemberUpdateRequest"],
    app?: string,
  ) {
    return dataOf(
      await this.ctx.client.PATCH("/api/v1/apps/{app_id}/members/{id}/", {
        params: { path: { app_id: app ?? this.ctx.config.applicationId, id } },
        body,
      }),
    );
  }

  async remove(id: string, app?: string) {
    return dataOf(
      await this.ctx.client.DELETE("/api/v1/apps/{app_id}/members/{id}/", {
        params: { path: { app_id: app ?? this.ctx.config.applicationId, id } },
      }),
    );
  }

  /** Effective application roles and capabilities for the signed-in user. */
  async entitlements(params?: { organization?: string; app?: string }) {
    return dataOf(
      await this.ctx.client.GET("/api/v1/user/entitlements/", {
        params: { query: definedQuery(params ?? {}) },
      }),
    );
  }
}

export interface VersionCheckResult {
  updateAvailable: boolean;
  /** The newest build, or null when there is nothing newer to name. */
  latest: { buildId: string; version: string; releaseLink: string; releasedAt: string } | null;
}

export interface Release {
  version: string;
  /** Plain text or Markdown written by the publisher: escape it before showing it. */
  releaseNotes: string;
  releaseLink: string;
  releasedAt: string;
}

export interface ReleaseNotesResult {
  current: Release;
  /** Newer builds, newest first. LokSTEP names at most 10. */
  newer: Release[];
}

const VERSION_CHECK_TIMEOUT_MS = 5_000;

function toRelease(release: components["schemas"]["RuntimeRelease"]): Release {
  return {
    version: release.version,
    releaseNotes: release.release_notes,
    releaseLink: release.release_link,
    releasedAt: release.released_at,
  };
}

export class VersionsModule {
  constructor(private readonly ctx: SdkContext) {}

  /**
   * Whether a newer build than `buildId` is out for the same app, channel, distribution, platform and
   * architecture. Anonymous: it never sends the API key or access token. An unknown or revoked build
   * throws a `LokSTEPError` with code `BUILD_IDENTITY_INVALID`, and a slow answer one with code `timeout`.
   */
  async check(
    buildId: string,
    opts: { signal?: AbortSignal; timeoutMs?: number } = {},
  ): Promise<VersionCheckResult> {
    return this.within(opts, async (signal) => {
      const { update_available, latest } = await dataOf(
        await this.ctx.client.POST("/api/v1/runtime/versions/check/", {
          body: { build_id: buildId },
          signal,
        }),
      );
      return {
        updateAvailable: update_available,
        latest: latest
          ? {
              buildId: latest.build_id,
              version: latest.version,
              releaseLink: latest.release_link,
              releasedAt: latest.released_at,
            }
          : null,
      };
    });
  }

  /**
   * The release notes of the installed build and of newer ones, for a "What's new" page. Pass the installation's
   * `licenseKey` in beta and dev builds: without a working one that opens the track, their notes come back empty.
   * Anonymous like `check`, and it fails the same way.
   */
  async releaseNotes(
    buildId: string,
    opts: { licenseKey?: string; signal?: AbortSignal; timeoutMs?: number } = {},
  ): Promise<ReleaseNotesResult> {
    return this.within(opts, async (signal) => {
      const { current, newer } = await dataOf(
        await this.ctx.client.POST("/api/v1/runtime/release-notes/", {
          body: { build_id: buildId, ...(opts.licenseKey ? { license_key: opts.licenseKey } : {}) },
          signal,
        }),
      );
      return { current: toRelease(current), newer: newer.map(toRelease) };
    });
  }

  /** Run `send`, and give up after `timeoutMs` or when the caller's signal aborts. */
  private async within<T>(
    opts: { signal?: AbortSignal; timeoutMs?: number },
    send: (signal: AbortSignal) => Promise<T>,
  ): Promise<T> {
    const timeoutMs = opts.timeoutMs ?? VERSION_CHECK_TIMEOUT_MS;
    if (!Number.isFinite(timeoutMs) || timeoutMs <= 0) {
      throw new Error("timeoutMs must be a positive number of milliseconds.");
    }
    const timeout = new AbortController();
    const timer = setTimeout(() => timeout.abort(), timeoutMs);
    const { signal, dispose } = linkSignals([timeout.signal, opts.signal]);
    try {
      return await send(signal);
    } catch (error) {
      if (timeout.signal.aborted && !opts.signal?.aborted) {
        throw new LokSTEPError({ message: "Request timed out.", code: "timeout", retryable: false });
      }
      throw error;
    } finally {
      clearTimeout(timer);
      dispose();
    }
  }
}
