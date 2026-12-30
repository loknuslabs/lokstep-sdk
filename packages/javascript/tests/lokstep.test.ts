import { beforeEach, describe, expect, it, vi } from "vitest";

import { LokSTEP, LokSTEPError, RegistrationClosedError } from "../src/index";
import { redact } from "../src/core/logging";
import { SDK_VERSION } from "../src/version";

const APP_ID = "11111111-1111-1111-1111-111111111111";

interface RecordedRequest {
  url: string;
  method: string;
  authorization: string | null;
  userAgent: string | null;
  body: string;
}

function recordedFetch(handler: (request: RecordedRequest, attempt: number) => Response) {
  const calls: RecordedRequest[] = [];
  const fetchImpl: typeof fetch = async (input, init) => {
    const request = new Request(input, init);
    const recorded = {
      url: request.url,
      method: request.method,
      authorization: request.headers.get("authorization"),
      userAgent: request.headers.get("user-agent"),
      body: await request.clone().text(),
    };
    calls.push(recorded);
    return handler(recorded, calls.length);
  };
  return { fetch: fetchImpl, calls };
}

function jsonResponse(body: unknown, status = 200, headers: Record<string, string> = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json", ...headers },
  });
}

describe("configuration", () => {
  it("calls api.lokstep.net unless told otherwise", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 0, results: [] }));
    await new LokSTEP({ applicationId: APP_ID, fetch }).public.products.list();
    expect(calls[0]?.url).toBe("https://api.lokstep.net/api/v1/public/apps/");
  });

  it("rejects a missing application id", () => {
    expect(() => new LokSTEP({ applicationId: "  " })).toThrow(/applicationId/);
  });

  it("rejects a non-http base URL", () => {
    expect(() => new LokSTEP({ applicationId: APP_ID, baseUrl: "ftp://example.com" })).toThrow(/baseUrl/);
  });

  it("rejects a non-positive timeout", () => {
    expect(() => new LokSTEP({ applicationId: APP_ID, timeout: 0 })).toThrow(/timeout/);
  });
});

describe("public API", () => {
  it("lists testimonials without credentials and scopes the application", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 0, results: [] }));
    const lokstep = new LokSTEP({
      applicationId: APP_ID,
      apiKey: "lk_prefix.secret",
      baseUrl: "https://api.example.com",
      fetch,
      retries: 0,
    });
    await lokstep.public.testimonials.list();
    expect(calls).toHaveLength(1);
    expect(calls[0]?.url).toBe(
      `https://api.example.com/api/v1/public/discover/testimonials/?app=${APP_ID}`,
    );
    expect(calls[0]?.authorization).toBeNull();
    expect(calls[0]?.userAgent).toBe(`lokstep-sdk-js/${SDK_VERSION}`);
  });

  it("lists public apps", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 1, results: [{ name: "Demo" }] }));
    const lokstep = new LokSTEP({ applicationId: APP_ID, baseUrl: "https://api.example.com", fetch, retries: 0 });
    const page = await lokstep.public.products.list({ search: "demo" });
    expect(page).toMatchObject({ count: 1 });
    expect(calls[0]?.url).toContain("/api/v1/public/apps/?");
    expect(calls[0]?.url).toContain("search=demo");
    expect(calls[0]?.authorization).toBeNull();
  });

  it("reports modules that are not in the OpenAPI contract", async () => {
    const lokstep = new LokSTEP({ applicationId: APP_ID, retries: 0 });
    await expect(lokstep.public.pricing.list()).rejects.toMatchObject({
      code: "unsupported",
      message: expect.stringContaining("OpenAPI contract"),
    });
    await expect(lokstep.public.features.get()).rejects.toBeInstanceOf(LokSTEPError);
    await expect(lokstep.public.announcements.list()).rejects.toMatchObject({ code: "unsupported" });
  });

  it("lists the latest downloads without authentication", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 0, results: [] }));
    const lokstep = new LokSTEP({ applicationId: APP_ID, baseUrl: "https://api.example.com", fetch, retries: 0 });
    await lokstep.public.downloads.list({ platform: "windows" });
    expect(calls[0]?.url).toContain("/api/v1/public/builds/?");
    expect(calls[0]?.url).toContain(`app=${APP_ID}`);
    expect(calls[0]?.url).toContain("latest=true");
    expect(calls[0]?.url).toContain("platform=windows");
    expect(calls[0]?.authorization).toBeNull();
  });

  it("lists the full release history as the changelog", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 0, results: [] }));
    const lokstep = new LokSTEP({ applicationId: APP_ID, baseUrl: "https://api.example.com", fetch, retries: 0 });
    await lokstep.public.changelog.list({ component: "client", pageSize: 5 });
    expect(calls[0]?.url).not.toContain("latest");
    expect(calls[0]?.url).toContain("component=client");
    expect(calls[0]?.url).toContain("page_size=5");
  });

  it("groups questions and posts by category", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 0, results: [] }));
    const lokstep = new LokSTEP({ applicationId: APP_ID, baseUrl: "https://api.example.com", fetch, retries: 0 });
    await lokstep.public.faq.categories();
    await lokstep.public.blog.categories();
    await lokstep.public.faq.list({ category: "c1", page: 2 });
    await lokstep.public.blog.list();
    const base = "https://api.example.com/api/v1/public/discover";
    expect(calls.map((call) => call.url)).toEqual([
      `${base}/faq-categories/?app=${APP_ID}`,
      `${base}/blog-categories/?app=${APP_ID}`,
      `${base}/faqs/?category=c1&page=2&app=${APP_ID}`,
      `${base}/blog-posts/?app=${APP_ID}`,
    ]);
  });

  it("reads the app's own terms, or null while there are none", async () => {
    const own = { version: "Acme 1.0", app_name: "Acme", terms_url: "https://a.test/t", privacy_url: "https://a.test/p" };
    const { fetch, calls } = recordedFetch((_, attempt) => jsonResponse({ current: attempt === 1 ? own : null }));
    const lokstep = new LokSTEP({ applicationId: APP_ID, baseUrl: "https://api.example.com", fetch, retries: 0 });
    const first = await lokstep.public.terms();
    expect(calls[0]?.url).toBe(`https://api.example.com/api/v1/public/terms/?app=${APP_ID}`);
    expect(calls[0]?.authorization).toBeNull();
    expect([first, await lokstep.public.terms()]).toEqual(expect.arrayContaining([own, null]));
  });

  it("retrieves one public build", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ id: "b1" }));
    const lokstep = new LokSTEP({ applicationId: APP_ID, baseUrl: "https://api.example.com", fetch, retries: 0 });
    await lokstep.public.changelog.get("b1");
    expect(calls[0]?.url).toBe(`https://api.example.com/api/v1/public/builds/b1/?app=${APP_ID}`);
  });
});

describe("license issuing and trials", () => {
  const options = (fetch: typeof globalThis.fetch) => ({
    applicationId: APP_ID,
    accessToken: "jwt-token",
    baseUrl: "https://api.example.com",
    fetch,
    retries: 0,
  });

  it("starts a free trial for the configured app", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ key: "k" }, 201));
    await new LokSTEP(options(fetch)).licensing.startTrial();
    expect(calls[0]?.method).toBe("POST");
    expect(calls[0]?.url).toBe("https://api.example.com/api/v1/licenses/trial/");
    expect(JSON.parse(calls[0]?.body ?? "{}")).toEqual({ app: APP_ID });
    expect(calls[0]?.authorization).toBe("Bearer jwt-token");
  });

  it("bulk issues beta keys by default", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 2, results: [] }, 201));
    await new LokSTEP(options(fetch)).licensing.issueBulk({ app: APP_ID, recipients: ["a@example.com", "b@example.com"] });
    expect(calls[0]?.url).toBe("https://api.example.com/api/v1/licenses/bulk/");
    expect(JSON.parse(calls[0]?.body ?? "{}")).toMatchObject({
      app: APP_ID,
      license_type: "beta",
      send_email: true,
      recipients: ["a@example.com", "b@example.com"],
    });
  });

  it("lets the caller choose the license type for bulk issue", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 1, results: [] }, 201));
    await new LokSTEP(options(fetch)).licensing.issueBulk({ app: APP_ID, count: 1, license_type: "development" });
    expect(JSON.parse(calls[0]?.body ?? "{}")).toMatchObject({ license_type: "development", count: 1 });
  });

  it("claims a key", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ key: "abc" }));
    await new LokSTEP(options(fetch)).licensing.claim("abc");
    expect(calls[0]?.url).toBe("https://api.example.com/api/v1/licenses/claim/");
    expect(JSON.parse(calls[0]?.body ?? "{}")).toEqual({ key: "abc" });
  });

  it("reads and updates license rules", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ allow_free_trial: true }));
    const lokstep = new LokSTEP(options(fetch));
    await lokstep.licensing.getRules();
    await lokstep.licensing.updateRules({ allow_free_trial: true, trial_days: 14 });
    expect(calls[0]?.url).toBe(`https://api.example.com/api/v1/apps/${APP_ID}/license-rules/`);
    expect(calls[1]?.method).toBe("PATCH");
    expect(JSON.parse(calls[1]?.body ?? "{}")).toEqual({ allow_free_trial: true, trial_days: 14 });
  });

  it("updates release notes by version", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse([]));
    await new LokSTEP(options(fetch)).builds.updateReleaseNotes({
      versionNumber: "2.0.0",
      component: "client",
      releaseNotes: "Fixes",
    });
    expect(calls[0]?.method).toBe("PATCH");
    expect(calls[0]?.url).toBe("https://api.example.com/api/v1/builds/release-notes/");
    expect(JSON.parse(calls[0]?.body ?? "{}")).toEqual({
      app: APP_ID,
      version_number: "2.0.0",
      component: "client",
      release_notes: "Fixes",
    });
  });
});

describe("authentication and errors", () => {
  it("sends an API key for authenticated modules and prefers it over a bearer token", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 0, results: [] }));
    const lokstep = new LokSTEP({
      applicationId: APP_ID,
      apiKey: "lk_prefix.secret",
      accessToken: "jwt-token",
      baseUrl: "https://api.example.com",
      fetch,
      retries: 0,
    });
    await lokstep.builds.list();
    expect(calls[0]?.authorization).toBe("Api-Key lk_prefix.secret");
  });

  it("sends a bearer token when no API key is configured", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 0, results: [] }));
    const lokstep = new LokSTEP({
      applicationId: APP_ID,
      accessToken: "jwt-token",
      baseUrl: "https://api.example.com",
      fetch,
      retries: 0,
    });
    await lokstep.licensing.list();
    expect(calls[0]?.url).toContain("/api/v1/licenses/");
    expect(calls[0]?.authorization).toBe("Bearer jwt-token");
  });

  it("requires credentials before calling an authenticated module", async () => {
    const lokstep = new LokSTEP({ applicationId: APP_ID, baseUrl: "https://api.example.com", retries: 0 });
    await expect(lokstep.feedback.list()).rejects.toMatchObject({ code: "authentication_required" });
  });

  it("normalizes error responses and drops stack traces", async () => {
    const { fetch } = recordedFetch(() =>
      jsonResponse(
        { detail: "License not found", traceback: "Traceback (most recent call last):\n  File \"app.py\"" },
        404,
        { "x-request-id": "req-1" },
      ),
    );
    const lokstep = new LokSTEP({
      applicationId: APP_ID,
      apiKey: "lk_prefix.secret",
      baseUrl: "https://api.example.com",
      fetch,
      retries: 0,
    });
    await expect(lokstep.builds.list()).rejects.toMatchObject({
      status: 404,
      message: "License not found",
      requestId: "req-1",
      retryable: false,
    });
  });

  it("retries a rate-limited GET and honors Retry-After", async () => {
    const { fetch, calls } = recordedFetch((_request, attempt) => {
      if (attempt === 1) {
        return jsonResponse({ detail: "slow down" }, 429, { "retry-after": "0" });
      }
      return jsonResponse({ count: 0, results: [] });
    });
    const lokstep = new LokSTEP({
      applicationId: APP_ID,
      apiKey: "lk_prefix.secret",
      baseUrl: "https://api.example.com",
      fetch,
      retries: 1,
      retryBaseDelayMs: 0,
    });
    await lokstep.builds.list();
    expect(calls).toHaveLength(2);
  });

  it("does not retry a non-idempotent request", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ detail: "unavailable" }, 503));
    const lokstep = new LokSTEP({
      applicationId: APP_ID,
      apiKey: "lk_prefix.secret",
      baseUrl: "https://api.example.com",
      fetch,
      retries: 2,
      retryBaseDelayMs: 0,
    });
    await expect(lokstep.licensing.claim("00000000-0000-4000-8000-000000000000")).rejects.toMatchObject({
      status: 503,
    });
    expect(calls).toHaveLength(1);
    expect(calls[0]?.authorization).toBe("Api-Key lk_prefix.secret");
  });

  it("surfaces request timeouts", async () => {
    const fetchImpl: typeof fetch = (input, init) =>
      new Promise((_resolve, reject) => {
        const request = input instanceof Request ? input : new Request(input, init);
        const signals = [init?.signal, request.signal].filter((value): value is AbortSignal => value instanceof AbortSignal);
        const abort = () => reject(new DOMException("The operation was aborted", "AbortError"));
        if (signals.some((item) => item.aborted)) {
          abort();
          return;
        }
        for (const item of signals) {
          item.addEventListener("abort", abort, { once: true });
        }
      });
    const lokstep = new LokSTEP({
      applicationId: APP_ID,
      baseUrl: "https://api.example.com",
      fetch: fetchImpl,
      timeout: 20,
      retries: 0,
    });
    await expect(lokstep.public.products.list()).rejects.toMatchObject({ code: "timeout", retryable: true });
  });
});

describe("logging and cache", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("redacts credentials from log fields", () => {
    expect(redact({ authorization: "Api-Key lk_prefix.secret", endpoint: "/api/v1/builds/" }, ["lk_prefix.secret"])).toEqual({
      authorization: "[redacted]",
      endpoint: "/api/v1/builds/",
    });
    expect(redact("token lk_prefix.secret", ["lk_prefix.secret"])).toBe("token [redacted]");
  });

  it("does not pass the API key to the logger", async () => {
    const lines: string[] = [];
    const { fetch } = recordedFetch(() => jsonResponse({ count: 0, results: [] }));
    const lokstep = new LokSTEP({
      applicationId: APP_ID,
      apiKey: "lk_prefix.secret",
      baseUrl: "https://api.example.com",
      fetch,
      retries: 0,
      logger: {
        debug(_message, fields) {
          lines.push(JSON.stringify(fields));
        },
      },
    });
    await lokstep.builds.list();
    expect(lines.join("\n")).not.toContain("lk_prefix.secret");
    expect(lines.join("\n")).toContain("/api/v1/builds/");
  });

  it("reuses a GET response when Cache-Control max-age is present", async () => {
    const { fetch, calls } = recordedFetch(() =>
      jsonResponse({ count: 0, results: [] }, 200, { "cache-control": "max-age=60" }),
    );
    const lokstep = new LokSTEP({
      applicationId: APP_ID,
      baseUrl: "https://api.example.com",
      fetch,
      retries: 0,
      cache: true,
    });
    await lokstep.public.testimonials.list();
    await lokstep.public.testimonials.list();
    expect(calls).toHaveLength(1);
  });
});

describe("registration", () => {
  const options = (fetch: typeof globalThis.fetch) => ({
    applicationId: APP_ID,
    apiKey: "lk_prefix.secret",
    baseUrl: "https://api.example.com",
    fetch,
    retries: 0,
  });

  it("reads the registration status for the configured app without credentials", async () => {
    const status = {
      app: APP_ID,
      mode: "beta",
      accepting_registration: false,
      requires_invitation: true,
      message: "Invite only.",
    };
    const { fetch, calls } = recordedFetch(() => jsonResponse(status));
    const result = await new LokSTEP(options(fetch)).registration.status();
    expect(calls[0]?.method).toBe("GET");
    expect(calls[0]?.url).toBe(`https://api.example.com/api/v1/public/apps/${APP_ID}/registration/`);
    expect(calls[0]?.authorization).toBeNull();
    expect(result.requires_invitation).toBe(true);
  });

  it("registers anonymously for the configured app", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ message: "ok" }, 202));
    await new LokSTEP(options(fetch)).registration.register({
      email: "a@example.com",
      password: "ValidPass123!",
      first_name: "Ada",
    });
    expect(calls[0]?.method).toBe("POST");
    expect(calls[0]?.url).toBe("https://api.example.com/api/v1/user/register/");
    expect(calls[0]?.authorization).toBeNull();
    expect(JSON.parse(calls[0]?.body ?? "{}")).toEqual({
      email: "a@example.com",
      password: "ValidPass123!",
      first_name: "Ada",
      app: APP_ID,
    });
  });

  it("registers without any credentials configured", async () => {
    const { fetch } = recordedFetch(() => jsonResponse({ message: "ok" }, 202));
    const lokstep = new LokSTEP({ applicationId: APP_ID, baseUrl: "https://api.example.com", fetch, retries: 0 });
    await expect(
      lokstep.registration.register({ email: "a@example.com", password: "ValidPass123!" }),
    ).resolves.toEqual({ message: "ok" });
  });

  it("sends the beta invitation token as invitation_token", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ message: "ok" }, 202));
    await new LokSTEP(options(fetch)).registration.register({
      email: "a@example.com",
      password: "ValidPass123!",
      invitationToken: "tok",
    });
    const body = JSON.parse(calls[0]?.body ?? "{}");
    expect(body.invitation_token).toBe("tok");
    expect(body).not.toHaveProperty("invitationToken");
  });

  it("lets the caller register for another app", async () => {
    const other = "22222222-2222-2222-2222-222222222222";
    const { fetch, calls } = recordedFetch(() => jsonResponse({ message: "ok" }, 202));
    await new LokSTEP(options(fetch)).registration.register(
      { email: "a@example.com", password: "ValidPass123!" },
      { app: other },
    );
    expect(JSON.parse(calls[0]?.body ?? "{}").app).toBe(other);
  });

  it("throws RegistrationClosedError for a private application", async () => {
    const { fetch } = recordedFetch(() =>
      jsonResponse(
        {
          detail: "This application is not accepting registrations yet.",
          code: "registration_closed",
          registration_mode: "private",
        },
        403,
      ),
    );
    const error = await new LokSTEP(options(fetch)).registration
      .register({ email: "a@example.com", password: "ValidPass123!" })
      .catch((caught: unknown) => caught);
    expect(error).toBeInstanceOf(RegistrationClosedError);
    expect(error).toBeInstanceOf(LokSTEPError);
    const closed = error as RegistrationClosedError;
    expect(closed.status).toBe(403);
    expect(closed.code).toBe("registration_closed");
    expect(closed.registrationMode).toBe("private");
    expect(closed.message).toBe("This application is not accepting registrations yet.");
    expect(closed.retryable).toBe(false);
  });

  it("does not turn other 403 responses into RegistrationClosedError", async () => {
    const { fetch } = recordedFetch(() => jsonResponse({ detail: "Nope." }, 403));
    const error = await new LokSTEP(options(fetch)).registration
      .register({ email: "a@example.com", password: "ValidPass123!" })
      .catch((caught: unknown) => caught);
    expect(error).toBeInstanceOf(LokSTEPError);
    expect(error).not.toBeInstanceOf(RegistrationClosedError);
  });
});

describe("audit and application members", () => {
  const options = (fetch: typeof globalThis.fetch) => ({
    applicationId: APP_ID,
    accessToken: "jwt-token",
    baseUrl: "https://api.example.com",
    fetch,
    retries: 0,
  });

  it("lists application audit logs for the configured app", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ count: 0, results: [] }));
    await new LokSTEP(options(fetch)).audit.forApp();
    expect(calls[0]?.url).toBe(`https://api.example.com/api/v1/apps/${APP_ID}/audit-logs/`);
    expect(calls[0]?.authorization).toBe("Bearer jwt-token");
  });

  it("grants an application role by email", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ message: "Access granted or invitation sent." }, 202));
    await new LokSTEP(options(fetch)).appMembers.grant({ email: "dev@example.com", role: "developer" });
    expect(calls[0]?.method).toBe("POST");
    expect(calls[0]?.url).toBe(`https://api.example.com/api/v1/apps/${APP_ID}/members/`);
    expect(JSON.parse(calls[0]?.body ?? "{}")).toEqual({ email: "dev@example.com", role: "developer" });
  });

  it("reads entitlements for the signed-in user", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ organizations: [] }));
    await new LokSTEP(options(fetch)).appMembers.entitlements();
    expect(calls[0]?.url).toBe("https://api.example.com/api/v1/user/entitlements/");
  });
});
