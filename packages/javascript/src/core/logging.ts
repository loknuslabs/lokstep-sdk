import { SDK_NAME, SDK_VERSION } from "../version";

const SENSITIVE_KEYS = new Set([
  "authorization",
  "apiKey",
  "api_key",
  "accessToken",
  "access_token",
  "token",
  "invitation",
  "invitationToken",
  "password",
  "secret",
  "cookie",
  "set-cookie",
]);

export interface SdkLogger {
  debug(message: string, fields?: Record<string, unknown>): void;
}

export function redact(value: unknown, secrets: readonly string[] = []): unknown {
  const hidden = secrets.filter((secret) => secret.length > 0);
  if (Array.isArray(value)) {
    return value.map((item) => redact(item, hidden));
  }
  if (value && typeof value === "object") {
    const output: Record<string, unknown> = {};
    for (const [key, item] of Object.entries(value)) {
      output[key] = SENSITIVE_KEYS.has(key) ? "[redacted]" : redact(item, hidden);
    }
    return output;
  }
  if (typeof value === "string") {
    let text = value;
    for (const secret of hidden) {
      text = text.split(secret).join("[redacted]");
    }
    if (/^\s*(api-key|bearer)\s+/i.test(text)) {
      return "[redacted]";
    }
    return text;
  }
  return value;
}

export function createLogger(
  debug: boolean,
  logger?: SdkLogger,
  secrets: readonly string[] = [],
): SdkLogger {
  const target =
    logger ??
    ({
      debug(message, fields) {
        if (!debug) {
          return;
        }
        console.debug(message, fields);
      },
    } satisfies SdkLogger);
  return {
    debug(message, fields) {
      target.debug(message, redact(fields, secrets) as Record<string, unknown> | undefined);
    },
  };
}

export function userAgent(): string | undefined {
  if (typeof window !== "undefined") {
    return undefined;
  }
  return `${SDK_NAME}/${SDK_VERSION}`;
}
