import { beforeEach, describe, expect, it, vi } from "vitest";

import { LokSTEP, LokSTEPError } from "../src/index";
import { redact } from "../src/core/logging";

const APP_ID = "11111111-1111-1111-1111-111111111111";

interface RecordedRequest {
  url: string;
  method: string;
  authorization: string | null;
  userAgent: string | null;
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
    expect(calls[0]?.userAgent).toBe("lokstep-sdk-js/0.1.0");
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
    await expect(lokstep.public.changelog.list()).rejects.toMatchObject({ code: "unsupported" });
    await expect(lokstep.public.announcements.list()).rejects.toMatchObject({ code: "unsupported" });
    await expect(lokstep.public.downloads.list()).rejects.toMatchObject({ code: "unsupported" });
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

  it("does not retry a non-idempotent validation request", async () => {
    const { fetch, calls } = recordedFetch(() => jsonResponse({ detail: "unavailable" }, 503));
    const lokstep = new LokSTEP({
      applicationId: APP_ID,
      baseUrl: "https://api.example.com",
      fetch,
      retries: 2,
      retryBaseDelayMs: 0,
    });
    await expect(
      lokstep.licensing.validate({ license_key: "00000000-0000-4000-8000-000000000000" }),
    ).rejects.toMatchObject({ status: 503 });
    expect(calls).toHaveLength(1);
    expect(calls[0]?.authorization).toBeNull();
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
