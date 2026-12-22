export class LokSTEPError extends Error {
  readonly status?: number;
  readonly code?: string;
  readonly requestId?: string;
  readonly retryable: boolean;
  readonly details?: unknown;

  constructor(props: {
    message: string;
    status?: number;
    code?: string;
    requestId?: string;
    retryable?: boolean;
    details?: unknown;
  }) {
    super(props.message);
    this.name = "LokSTEPError";
    this.status = props.status;
    this.code = props.code;
    this.requestId = props.requestId;
    this.retryable = props.retryable ?? false;
    this.details = props.details;
  }
}

export const REGISTRATION_CLOSED_CODE = "registration_closed";

/**
 * The application is private and is not accepting registrations yet. Show the user a "not ready" message
 * instead of a generic failure.
 */
export class RegistrationClosedError extends LokSTEPError {
  readonly registrationMode: string;

  constructor(props: {
    message: string;
    status?: number;
    requestId?: string;
    registrationMode?: string;
    details?: unknown;
  }) {
    super({
      message: props.message,
      status: props.status ?? 403,
      code: REGISTRATION_CLOSED_CODE,
      requestId: props.requestId,
      retryable: false,
      details: props.details,
    });
    this.name = "RegistrationClosedError";
    this.registrationMode = props.registrationMode ?? "private";
  }
}

export function unsupported(moduleName: string): LokSTEPError {
  return new LokSTEPError({
    message: `lokstep.public.${moduleName} is not in the OpenAPI contract.`,
    code: "unsupported",
    retryable: false,
  });
}

const REQUEST_ID_HEADERS = ["x-request-id", "request-id"];

export function requestIdFrom(headers: Headers): string | undefined {
  for (const name of REQUEST_ID_HEADERS) {
    const value = headers.get(name);
    if (value) {
      return value;
    }
  }
  return undefined;
}

function looksLikeTrace(text: string): boolean {
  return /traceback \(most recent call last\)|^\s*at\s+.+\(.+:\d+:\d+\)/im.test(text);
}

function messageFromBody(body: unknown, fallback: string): { message: string; code?: string; details?: unknown } {
  if (!body || typeof body !== "object") {
    return { message: fallback };
  }
  const record = { ...(body as Record<string, unknown>) };
  delete record.traceback;
  delete record.trace;
  delete record.stack;
  delete record.exception;
  let code = typeof record.code === "string" ? record.code : undefined;
  // The runtime and CI routes answer `{"error": "BUILD_IDENTITY_INVALID"}`: there the error is the code.
  if (code === undefined && typeof record.error === "string" && /^[A-Z][A-Z0-9_]*$/.test(record.error)) {
    code = record.error;
  }
  const detail = record.detail;
  if (typeof detail === "string" && !looksLikeTrace(detail)) {
    return { message: detail, code, details: undefined };
  }
  if (Array.isArray(detail) || (detail && typeof detail === "object")) {
    return { message: fallback, code, details: detail };
  }
  if (typeof record.message === "string" && !looksLikeTrace(record.message)) {
    return { message: record.message, code };
  }
  if (typeof record.error === "string" && !looksLikeTrace(record.error)) {
    return { message: record.error, code };
  }
  return { message: fallback, code };
}

export async function errorFromResponse(response: Response): Promise<LokSTEPError> {
  const status = response.status;
  const retryable = status === 429 || status >= 500;
  const fallback = `Request failed with status ${status}`;
  const raw = await response.text();
  if (!raw.trim()) {
    return new LokSTEPError({
      message: fallback,
      status,
      requestId: requestIdFrom(response.headers),
      retryable,
    });
  }
  try {
    const body: unknown = JSON.parse(raw);
    const parsed = messageFromBody(body, fallback);
    if (status === 403 && parsed.code === REGISTRATION_CLOSED_CODE) {
      const mode = (body as Record<string, unknown>).registration_mode;
      return new RegistrationClosedError({
        message: parsed.message,
        status,
        requestId: requestIdFrom(response.headers),
        registrationMode: typeof mode === "string" ? mode : undefined,
      });
    }
    return new LokSTEPError({
      message: parsed.message,
      status,
      code: parsed.code,
      requestId: requestIdFrom(response.headers),
      retryable,
      details: parsed.details,
    });
  } catch {
    return new LokSTEPError({
      message: fallback,
      status,
      requestId: requestIdFrom(response.headers),
      retryable,
    });
  }
}
