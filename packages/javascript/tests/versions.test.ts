import { afterEach, describe, expect, it, vi } from "vitest";

import { LokSTEP, LokSTEPError } from "../src/index";
import { isRuntimeUrl } from "../src/core/fetch";

const APP_ID = "11111111-1111-1111-1111-111111111111";
const BUILD_ID = "22222222-2222-2222-2222-222222222222";
const NEWER = {
  build_id: "33333333-3333-3333-3333-333333333333",
  version: "3.20.0",
  release_link: "https://example.com/releases/3.20.0",
  released_at: "2026-12-22T10:00:00Z",
};

function client(respond: (request: Request) => Response | Promise<Response>, options = {}) {
  const calls: Request[] = [];
  const fetchImpl: typeof fetch = async (input, init) => {
    const request = new Request(input, init);
    calls.push(request.clone());
    return respond(request);
  };
  const lokstep = new LokSTEP({
    applicationId: APP_ID,
    baseUrl: "https://api.example.com",
    fetch: fetchImpl,
    ...options,
  });
  return { lokstep, calls };
}

function json(body: unknown, status = 200) {
  return new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json" } });
}

/** A server that never answers: it only ends when the request is aborted. */
function hang(request: Request): Promise<Response> {
  return new Promise((_, reject) => {
    const abort = () => reject(new DOMException("aborted", "AbortError"));
    if (request.signal.aborted) {
      abort();
    }
    request.signal.addEventListener("abort", abort);
  });
}

afterEach(() => {
  vi.useRealTimers();
});

describe("versions.check", () => {
  it("returns camelCased latest", async () => {
    const { lokstep, calls } = client(() => json({ update_available: true, latest: NEWER }));
    await expect(lokstep.versions.check(BUILD_ID)).resolves.toEqual({
      updateAvailable: true,
      latest: {
        buildId: NEWER.build_id,
        version: "3.20.0",
        releaseLink: NEWER.release_link,
        releasedAt: NEWER.released_at,
      },
    });
    expect(calls).toHaveLength(1);
    expect(calls[0]?.method).toBe("POST");
    expect(calls[0]?.url).toBe("https://api.example.com/api/v1/runtime/versions/check/");
    expect(await calls[0]?.json()).toEqual({ build_id: BUILD_ID });
  });

  it("works with no apiKey or accessToken", async () => {
    const { lokstep } = client(() => json({ update_available: false, latest: null }));
    await expect(lokstep.versions.check(BUILD_ID)).resolves.toEqual({ updateAvailable: false, latest: null });
  });

  it.each([{ apiKey: "lk_prefix.secret" }, { accessToken: "user-token" }])(
    "never sends Authorization, even with %o",
    async (credentials) => {
      const { lokstep, calls } = client(() => json({ update_available: false, latest: null }), credentials);
      await lokstep.versions.check(BUILD_ID);
      // The raw client goes through the same rule, even when a caller adds the header by hand.
      await lokstep.raw.POST("/api/v1/runtime/versions/check/", {
        body: { build_id: BUILD_ID },
        headers: { Authorization: "Bearer by-hand" },
      });
      expect(calls.map((call) => call.headers.has("authorization"))).toEqual([false, false]);
    },
  );

  it("throws LokSTEPError with code BUILD_IDENTITY_INVALID on 404", async () => {
    const { lokstep, calls } = client(() => json({ error: "BUILD_IDENTITY_INVALID" }, 404));
    const error = await lokstep.versions.check(BUILD_ID).catch((caught: unknown) => caught);
    expect(error).toBeInstanceOf(LokSTEPError);
    expect(error).toMatchObject({ code: "BUILD_IDENTITY_INVALID", status: 404, retryable: false });
    expect(calls).toHaveLength(1);
  });

  it("gives up after timeoutMs, 5 seconds by default", async () => {
    vi.useFakeTimers();
    const { lokstep, calls } = client(hang);
    let settled = false;
    const result = lokstep.versions.check(BUILD_ID).catch((error: unknown) => error);
    void result.then(() => (settled = true));
    await vi.advanceTimersByTimeAsync(4_999);
    expect(settled).toBe(false);
    await vi.advanceTimersByTimeAsync(1);
    expect(await result).toMatchObject({ code: "timeout" });
    expect(calls).toHaveLength(1);
    expect(vi.getTimerCount()).toBe(0);
  });

  it("reports the caller's own cancellation as cancelled, not as a timeout", async () => {
    const { lokstep } = client(hang);
    const controller = new AbortController();
    const result = lokstep.versions.check(BUILD_ID, { signal: controller.signal });
    controller.abort();
    await expect(result).rejects.toMatchObject({ code: "cancelled" });
  });

  it("rejects a timeoutMs that isn't positive", async () => {
    const { lokstep, calls } = client(() => json({ update_available: false, latest: null }));
    await expect(lokstep.versions.check(BUILD_ID, { timeoutMs: 0 })).rejects.toThrow(/timeoutMs/);
    expect(calls).toHaveLength(0);
  });

  describe("where AbortSignal.any is missing", () => {
    const original = AbortSignal.any;
    afterEach(() => {
      AbortSignal.any = original;
    });

    it("still answers, times out and cancels, and leaves no listeners behind", async () => {
      // @ts-expect-error Older React Native engines don't have it.
      delete AbortSignal.any;
      const answers = client(() => json({ update_available: false, latest: null }));
      const controller = new AbortController();
      const added = vi.spyOn(controller.signal, "addEventListener");
      const removed = vi.spyOn(controller.signal, "removeEventListener");
      await answers.lokstep.versions.check(BUILD_ID, { signal: controller.signal });
      expect(added).toHaveBeenCalled();
      expect(removed.mock.calls.length).toBeGreaterThanOrEqual(added.mock.calls.length);

      const { lokstep } = client(hang);
      await expect(lokstep.versions.check(BUILD_ID, { timeoutMs: 20 })).rejects.toMatchObject({ code: "timeout" });
      const cancelled = lokstep.versions.check(BUILD_ID, { signal: controller.signal });
      controller.abort();
      await expect(cancelled).rejects.toMatchObject({ code: "cancelled" });
      await expect(lokstep.versions.check(BUILD_ID, { signal: controller.signal })).rejects.toMatchObject({
        code: "cancelled",
      });
    });
  });
});

describe("isRuntimeUrl", () => {
  it.each([
    ["https://api.example.com/api/v1/runtime/versions/check/", true],
    ["https://example.com/lokstep/api/v1/runtime/license/validate/", true],
    ["https://api.example.com/api/v1/licenses/", false],
    ["https://api.example.com/api/v1/licenses/?next=/api/v1/runtime/", false],
  ])("%s -> %s", (url, expected) => {
    expect(isRuntimeUrl(url)).toBe(expected);
  });
});

describe("versions.releaseNotes", () => {
  const release = (version: string, notes = `Notes ${version}`) => ({
    version,
    release_notes: notes,
    release_link: `https://example.com/${version}`,
    released_at: "2026-12-22T10:00:00Z",
  });

  it("returns camelCased releases and sends the license key only when there is one", async () => {
    const { lokstep, calls } = client(() => json({ current: release("1.0.0"), newer: [release("1.1.0")] }));
    const result = await lokstep.versions.releaseNotes(BUILD_ID, { licenseKey: "key-1" });
    expect(result.newer.map((item) => item.version)).toEqual(["1.1.0"]);
    expect(result.current).toEqual({
      version: "1.0.0",
      releaseNotes: "Notes 1.0.0",
      releaseLink: "https://example.com/1.0.0",
      releasedAt: "2026-12-22T10:00:00Z",
    });
    await lokstep.versions.releaseNotes(BUILD_ID);
    expect(calls[0]?.url).toBe("https://api.example.com/api/v1/runtime/release-notes/");
    expect(await Promise.all(calls.map((call) => call.json()))).toEqual([
      { build_id: BUILD_ID, license_key: "key-1" },
      { build_id: BUILD_ID },
    ]);
  });

  it("never sends credentials, and gives up in time", async () => {
    const { lokstep, calls } = client(() => json({ current: release("1.0.0"), newer: [] }), { apiKey: "lk_a.b" });
    await lokstep.versions.releaseNotes(BUILD_ID);
    expect(calls[0]?.headers.get("authorization")).toBeNull();
    const slow = client(hang).lokstep;
    await expect(slow.versions.releaseNotes(BUILD_ID, { timeoutMs: 20 })).rejects.toMatchObject({ code: "timeout" });
  });
});
