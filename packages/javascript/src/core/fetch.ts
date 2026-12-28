import { errorFromResponse, LokSTEPError } from "./errors";
import { createLogger, userAgent, type SdkLogger } from "./logging";
import type { ResolvedConfig } from "./config";
import { linkSignals } from "./signals";

interface CacheEntry {
  expiresAt: number;
  status: number;
  headers: [string, string][];
  body: ArrayBuffer;
}

/**
 * LokSTEP's runtime routes (license validation, version checks) are anonymous. Client apps call them
 * with whatever credentials the instance has, and a key shipped in a browser bundle must never be sent.
 */
export function isRuntimeUrl(url: string): boolean {
  return new URL(url, "https://api.lokstep.net").pathname.includes("/api/v1/runtime/");
}

function isPublicUrl(url: string): boolean {
  const path = new URL(url, "https://api.lokstep.net").pathname;
  return (
    isRuntimeUrl(url) ||
    path.includes("/api/v1/public/") ||
    // Registration is anonymous: a credential would turn it into a staff or forbidden request.
    path.includes("/api/v1/user/register/") ||
    // The code or refresh token in the form is the only credential here.
    path.includes("/api/v1/portal-sign-in/token/")
  );
}

function isIdempotent(method: string): boolean {
  return method === "GET" || method === "HEAD";
}

function endpointOf(url: string): string {
  try {
    return new URL(url).pathname;
  } catch {
    return url.split("?")[0] ?? url;
  }
}

function retryAfterMs(response: Response | undefined, fallback: number): number {
  const header = response?.headers.get("retry-after");
  if (!header) {
    return fallback;
  }
  const seconds = Number(header);
  if (Number.isFinite(seconds)) {
    return Math.min(Math.max(seconds * 1000, 0), 30_000);
  }
  const when = Date.parse(header);
  if (Number.isFinite(when)) {
    return Math.min(Math.max(when - Date.now(), 0), 30_000);
  }
  return fallback;
}

function cacheControlMaxAge(headers: Headers): number | undefined {
  const header = headers.get("cache-control");
  if (!header) {
    return undefined;
  }
  const match = /max-age=(\d+)/i.exec(header);
  if (!match) {
    return undefined;
  }
  return Number(match[1]) * 1000;
}

function applyAuth(request: Request, config: ResolvedConfig): void {
  if (isPublicUrl(request.url)) {
    request.headers.delete("authorization");
    return;
  }
  if (!config.apiKey && !config.accessToken) {
    throw new LokSTEPError({
      message: "This endpoint requires an apiKey or accessToken.",
      code: "authentication_required",
      retryable: false,
    });
  }
  const value = config.apiKey ? `Api-Key ${config.apiKey}` : `Bearer ${config.accessToken}`;
  request.headers.set("authorization", value);
}

export function createSdkFetch(config: ResolvedConfig): typeof fetch {
  const baseFetch = config.fetch ?? globalThis.fetch.bind(globalThis);
  const secrets = [config.apiKey, config.accessToken].filter((value): value is string => Boolean(value));
  const logger: SdkLogger = createLogger(config.debug, config.logger, secrets);
  const agent = userAgent();
  const cache = new Map<string, CacheEntry>();

  return async (input, init) => {
    const original = new Request(input, init);
    if (agent) {
      original.headers.set("user-agent", agent);
    }
    applyAuth(original, config);
    const method = original.method.toUpperCase();
    const idempotent = isIdempotent(method);
    const maxAttempts = idempotent ? config.retries + 1 : 1;
    const cacheKey = `${method} ${original.url}`;

    if (config.cache && method === "GET") {
      const hit = cache.get(cacheKey);
      if (hit && hit.expiresAt > Date.now()) {
        logger.debug("lokstep request", {
          method,
          endpoint: endpointOf(original.url),
          durationMs: 0,
          status: hit.status,
          attempt: 1,
        });
        return new Response(hit.body.slice(0), {
          status: hit.status,
          headers: hit.headers,
        });
      }
    }

    let lastError: unknown;
    for (let attempt = 1; attempt <= maxAttempts; attempt += 1) {
      const start = performance.now();
      const timeout = new AbortController();
      const timer = setTimeout(() => timeout.abort(), config.timeout);
      const { signal, dispose } = linkSignals([timeout.signal, original.signal]);
      try {
        const request = new Request(original, { signal });
        const response = await baseFetch(request, { signal });
        const durationMs = Math.round(performance.now() - start);
        const retryableStatus = response.status === 429 || response.status >= 500;
        logger.debug("lokstep request", {
          method,
          endpoint: endpointOf(original.url),
          durationMs,
          status: response.status,
          attempt,
        });
        if (retryableStatus && attempt < maxAttempts) {
          await response.arrayBuffer().catch(() => undefined);
          await sleep(retryAfterMs(response, config.retryBaseDelayMs * 2 ** (attempt - 1)));
          continue;
        }
        if (!response.ok) {
          throw await errorFromResponse(response);
        }
        if (config.cache && method === "GET") {
          const maxAge = cacheControlMaxAge(response.headers);
          if (maxAge && maxAge > 0) {
            const body = await response.arrayBuffer();
            cache.set(cacheKey, {
              expiresAt: Date.now() + maxAge,
              status: response.status,
              headers: [...headerEntries(response.headers)],
              body,
            });
            return new Response(body.slice(0), {
              status: response.status,
              headers: response.headers,
            });
          }
        }
        return response;
      } catch (error) {
        if (original.signal.aborted) {
          throw new LokSTEPError({
            message: "Request was cancelled.",
            code: "cancelled",
            retryable: false,
          });
        }
        if (timeout.signal.aborted) {
          const timedOut = new LokSTEPError({
            message: "Request timed out.",
            code: "timeout",
            retryable: idempotent,
          });
          logger.debug("lokstep request", {
            method,
            endpoint: endpointOf(original.url),
            durationMs: Math.round(performance.now() - start),
            status: undefined,
            attempt,
          });
          if (!idempotent || attempt >= maxAttempts) {
            throw timedOut;
          }
          lastError = timedOut;
          await sleep(retryAfterMs(undefined, config.retryBaseDelayMs * 2 ** (attempt - 1)));
          continue;
        }
        if (error instanceof LokSTEPError) {
          if (!error.retryable || attempt >= maxAttempts) {
            throw error;
          }
          lastError = error;
          await sleep(retryAfterMs(undefined, config.retryBaseDelayMs * 2 ** (attempt - 1)));
          continue;
        }
        lastError = error;
        logger.debug("lokstep request", {
          method,
          endpoint: endpointOf(original.url),
          durationMs: Math.round(performance.now() - start),
          status: undefined,
          attempt,
        });
        if (attempt >= maxAttempts) {
          break;
        }
        await sleep(retryAfterMs(undefined, config.retryBaseDelayMs * 2 ** (attempt - 1)));
      } finally {
        clearTimeout(timer);
        dispose();
      }
    }
    if (lastError instanceof LokSTEPError) {
      throw lastError;
    }
    throw new LokSTEPError({
      message: "Network request failed.",
      code: "network",
      retryable: true,
    });
  };
}

function headerEntries(headers: Headers): [string, string][] {
  const entries: [string, string][] = [];
  headers.forEach((value, key) => {
    entries.push([key, value]);
  });
  return entries;
}

function sleep(ms: number): Promise<void> {
  if (ms <= 0) {
    return Promise.resolve();
  }
  return new Promise((resolve) => {
    setTimeout(resolve, ms);
  });
}
