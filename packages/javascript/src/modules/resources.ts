import type { ApiClient } from "../client/create-api";
import type { ResolvedConfig } from "../core/config";
import { LokSTEPError, unsupported } from "../core/errors";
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
    private readonly path: "/api/v1/public/discover/testimonials/" | "/api/v1/public/discover/blog-posts/" | "/api/v1/public/discover/faqs/" | "/api/v1/public/discover/newsletters/",
    private readonly itemPath: "/api/v1/public/discover/testimonials/{id}/" | "/api/v1/public/discover/blog-posts/{id}/" | "/api/v1/public/discover/faqs/{id}/" | "/api/v1/public/discover/newsletters/{id}/",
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
  readonly blog: ResourceList;
  readonly faq: ResourceList;
  readonly changelog: UnsupportedResource;
  readonly announcements: UnsupportedResource;
  readonly downloads: UnsupportedResource;
  readonly newsletters: ResourceList;

  constructor(ctx: SdkContext) {
    this.testimonials = new ResourceList(
      ctx,
      "/api/v1/public/discover/testimonials/",
      "/api/v1/public/discover/testimonials/{id}/",
    );
    this.blog = new ResourceList(
      ctx,
      "/api/v1/public/discover/blog-posts/",
      "/api/v1/public/discover/blog-posts/{id}/",
    );
    this.faq = new ResourceList(ctx, "/api/v1/public/discover/faqs/", "/api/v1/public/discover/faqs/{id}/");
    this.newsletters = new ResourceList(
      ctx,
      "/api/v1/public/discover/newsletters/",
      "/api/v1/public/discover/newsletters/{id}/",
    );
    this.products = new Products(ctx);
    this.pricing = new UnsupportedResource("pricing");
    this.features = new UnsupportedResource("features");
    this.changelog = new UnsupportedResource("changelog");
    this.announcements = new UnsupportedResource("announcements");
    this.downloads = new UnsupportedResource("downloads");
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

  async validate(body: components["schemas"]["PatchedLicenseKeyAndChecksumValidateRequest"]) {
    const result = await this.ctx.client.PATCH("/api/v1/license/validate/", { body });
    return result.data ?? null;
  }
}

export class BuildsModule {
  constructor(private readonly ctx: SdkContext) {}

  get raw(): ApiClient {
    return this.ctx.client;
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
