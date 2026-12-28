import type { SdkLogger } from "./logging";

export interface LokSTEPOptions {
  baseUrl?: string;
  applicationId: string;
  apiKey?: string;
  accessToken?: string;
  timeout?: number;
  debug?: boolean;
  retries?: number;
  cache?: boolean;
  fetch?: typeof fetch;
  logger?: SdkLogger;
  retryBaseDelayMs?: number;
}

export interface ResolvedConfig {
  baseUrl: string;
  applicationId: string;
  apiKey?: string;
  accessToken?: string;
  timeout: number;
  debug: boolean;
  retries: number;
  cache: boolean;
  fetch?: typeof fetch;
  logger?: SdkLogger;
  retryBaseDelayMs: number;
}

export function requiredText(value: string, name: string): string {
  const trimmed = value.trim();
  if (!trimmed) {
    throw new Error(`${name} is required.`);
  }
  if (/[\r\n]/.test(trimmed)) {
    throw new Error(`${name} contains an invalid character.`);
  }
  return trimmed;
}

export function httpUrl(value: string, name: string): URL {
  let parsed: URL;
  try {
    parsed = new URL(value);
  } catch {
    throw new Error(`${name} must be an absolute http(s) URL.`);
  }
  if (parsed.protocol !== "http:" && parsed.protocol !== "https:") {
    throw new Error(`${name} must be an absolute http(s) URL.`);
  }
  return parsed;
}

function optionalSecret(value: string | undefined, name: string): string | undefined {
  if (value === undefined) {
    return undefined;
  }
  return requiredText(value, name);
}

export function resolveConfig(options: LokSTEPOptions): ResolvedConfig {
  const applicationId = requiredText(options.applicationId ?? "", "applicationId");
  const baseUrlInput = (options.baseUrl ?? "https://api.lokstep.net").trim().replace(/\/+$/, "");
  const parsed = httpUrl(baseUrlInput, "baseUrl");
  const timeout = options.timeout ?? 10_000;
  if (!Number.isFinite(timeout) || timeout <= 0) {
    throw new Error("timeout must be a positive number of milliseconds.");
  }
  const retries = options.retries ?? 2;
  if (!Number.isInteger(retries) || retries < 0) {
    throw new Error("retries must be a non-negative integer.");
  }
  const retryBaseDelayMs = options.retryBaseDelayMs ?? 200;
  if (!Number.isFinite(retryBaseDelayMs) || retryBaseDelayMs < 0) {
    throw new Error("retryBaseDelayMs must be a non-negative number of milliseconds.");
  }
  return {
    baseUrl: parsed.toString().replace(/\/+$/, ""),
    applicationId,
    apiKey: optionalSecret(options.apiKey, "apiKey"),
    accessToken: optionalSecret(options.accessToken, "accessToken"),
    timeout,
    debug: options.debug ?? false,
    retries,
    cache: options.cache ?? false,
    fetch: options.fetch,
    logger: options.logger,
    retryBaseDelayMs,
  };
}
