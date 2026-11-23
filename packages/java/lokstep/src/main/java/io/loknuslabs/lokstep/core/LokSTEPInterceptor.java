package io.loknuslabs.lokstep.core;

import java.io.IOException;
import java.time.Duration;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import okhttp3.Interceptor;
import okhttp3.MediaType;
import okhttp3.Protocol;
import okhttp3.Request;
import okhttp3.Response;
import okhttp3.ResponseBody;

/** Applies authentication, retries, logging, and an optional GET cache. */
public final class LokSTEPInterceptor implements Interceptor {
  static final String USER_AGENT = "lokstep-sdk-java/0.3.0";

  private final LokSTEPConfig config;
  private final Map<String, CachedResponse> cache = new ConcurrentHashMap<>();

  public LokSTEPInterceptor(LokSTEPConfig config) {
    this.config = config;
  }

  @Override
  public Response intercept(Chain chain) throws IOException {
    Request request = prepare(chain.request());
    String method = request.method().toUpperCase(Locale.ROOT);
    boolean idempotent = "GET".equals(method) || "HEAD".equals(method);
    int attempts = idempotent ? config.getRetries() + 1 : 1;
    String cacheKey = method + " " + request.url();
    if (config.isCache() && "GET".equals(method)) {
      CachedResponse cached = cache.get(cacheKey);
      if (cached != null && cached.expiresAtMillis > System.currentTimeMillis()) {
        log(method, request, 0, cached.status, 1);
        return cached.toResponse(request);
      }
    }
    LokSTEPException lastError = null;
    for (int attempt = 1; attempt <= attempts; attempt++) {
      long started = System.nanoTime();
      try {
        Response response = chain.proceed(request);
        int status = response.code();
        log(method, request, elapsed(started), status, attempt);
        boolean retryableStatus = status == 429 || status >= 500;
        if (retryableStatus && attempt < attempts) {
          long delay = delayMillis(attempt, response);
          response.close();
          sleep(delay);
          continue;
        }
        if (status >= 400) {
          LokSTEPException error = errorFrom(response);
          response.close();
          throw error;
        }
        if (config.isCache() && "GET".equals(method)) {
          Long maxAge = maxAgeMillis(response.header("Cache-Control"));
          if (maxAge != null && maxAge > 0) {
            byte[] body = response.body() == null ? new byte[0] : response.body().bytes();
            MediaType mediaType = response.body() == null ? null : response.body().contentType();
            CachedResponse stored =
                new CachedResponse(
                    status,
                    response.headers().toMultimap(),
                    body,
                    mediaType == null ? null : mediaType.toString(),
                    System.currentTimeMillis() + maxAge);
            cache.put(cacheKey, stored);
            response.close();
            return stored.toResponse(request);
          }
        }
        return response;
      } catch (LokSTEPException error) {
        if (!error.isRetryable() || attempt >= attempts) {
          throw error;
        }
        lastError = error;
        sleep(delayMillis(attempt, null));
      } catch (IOException error) {
        boolean timedOut =
            error instanceof java.net.SocketTimeoutException
                || error.getCause() instanceof java.net.SocketTimeoutException
                || (error.getMessage() != null
                    && error.getMessage().toLowerCase(Locale.ROOT).contains("timeout"));
        lastError =
            new LokSTEPException(
                timedOut ? "Request timed out." : "Network request failed.",
                null,
                timedOut ? "timeout" : "network",
                null,
                idempotent);
        log(method, request, elapsed(started), null, attempt);
        if (!idempotent || attempt >= attempts) {
          throw lastError;
        }
        sleep(delayMillis(attempt, null));
      }
    }
    if (lastError != null) {
      throw lastError;
    }
    throw new LokSTEPException("Network request failed.", null, "network", null, true);
  }

  private Request prepare(Request request) {
    String path = request.url().encodedPath();
    Request.Builder builder = request.newBuilder().header("User-Agent", USER_AGENT);
    // Registration is anonymous: a credential would turn it into a staff or forbidden request.
    if (path.contains("/api/v1/public/")
        || path.contains("/api/v1/license/validate/")
        || path.contains("/api/v1/user/register/")) {
      return builder.removeHeader("Authorization").build();
    }
    if (config.getApiKey() == null && config.getAccessToken() == null) {
      throw new LokSTEPException(
          "This endpoint requires an apiKey or accessToken.",
          null,
          "authentication_required",
          null,
          false);
    }
    String value =
        config.getApiKey() != null
            ? "Api-Key " + config.getApiKey()
            : "Bearer " + config.getAccessToken();
    return builder.header("Authorization", value).build();
  }

  private void log(String method, Request request, long durationMs, Integer status, int attempt) {
    String statusText = status == null ? "" : Integer.toString(status);
    config
        .getLogger()
        .debug(
            "lokstep request method="
                + method
                + " endpoint="
                + request.url().encodedPath()
                + " durationMs="
                + durationMs
                + " status="
                + statusText
                + " attempt="
                + attempt);
  }

  private long delayMillis(int attempt, Response response) {
    long fallback = Math.min(config.getRetryBaseDelayMillis() * (1L << (attempt - 1)), 30_000L);
    if (response == null) {
      return fallback;
    }
    String header = response.header("Retry-After");
    if (header == null || header.isBlank()) {
      return fallback;
    }
    try {
      return Math.min(Math.max((long) (Double.parseDouble(header) * 1000L), 0L), 30_000L);
    } catch (NumberFormatException ignored) {
      try {
        ZonedDateTime when = ZonedDateTime.parse(header, DateTimeFormatter.RFC_1123_DATE_TIME);
        return Math.min(
            Math.max(Duration.between(ZonedDateTime.now(), when).toMillis(), 0L), 30_000L);
      } catch (RuntimeException exception) {
        return fallback;
      }
    }
  }

  private static LokSTEPException errorFrom(Response response) throws IOException {
    int status = response.code();
    boolean retryable = status == 429 || status >= 500;
    String fallback = "Request failed with status " + status;
    String requestId = response.header("X-Request-Id");
    if (requestId == null) {
      requestId = response.header("Request-Id");
    }
    String raw = response.body() == null ? "" : response.body().string();
    if (raw.isBlank()) {
      return new LokSTEPException(fallback, status, null, requestId, retryable);
    }
    if (status == 403 && RegistrationClosedException.CODE.equals(jsonString(raw, "code"))) {
      String closedMessage = jsonString(raw, "detail");
      return new RegistrationClosedException(
          closedMessage == null || closedMessage.toLowerCase(Locale.ROOT).contains("traceback")
              ? fallback
              : closedMessage,
          status,
          requestId,
          jsonString(raw, "registration_mode"));
    }
    String detail = jsonString(raw, "detail");
    if (detail != null && !detail.toLowerCase(Locale.ROOT).contains("traceback")) {
      return new LokSTEPException(detail, status, jsonString(raw, "code"), requestId, retryable);
    }
    String message = jsonString(raw, "message");
    if (message != null && !message.toLowerCase(Locale.ROOT).contains("traceback")) {
      return new LokSTEPException(message, status, jsonString(raw, "code"), requestId, retryable);
    }
    return new LokSTEPException(fallback, status, jsonString(raw, "code"), requestId, retryable);
  }

  private static String jsonString(String json, String key) {
    String needle = "\"" + key + "\"";
    int index = json.indexOf(needle);
    if (index < 0) {
      return null;
    }
    int colon = json.indexOf(':', index + needle.length());
    if (colon < 0) {
      return null;
    }
    int cursor = colon + 1;
    while (cursor < json.length() && Character.isWhitespace(json.charAt(cursor))) {
      cursor++;
    }
    if (cursor >= json.length() || json.charAt(cursor) != '"') {
      return null;
    }
    int end = json.indexOf('"', cursor + 1);
    if (end < 0) {
      return null;
    }
    return json.substring(cursor + 1, end);
  }

  private static Long maxAgeMillis(String header) {
    if (header == null) {
      return null;
    }
    for (String part : header.split(",")) {
      String item = part.trim().toLowerCase(Locale.ROOT);
      if (item.startsWith("max-age=")) {
        try {
          return Long.parseLong(item.substring("max-age=".length()).trim()) * 1000L;
        } catch (NumberFormatException ignored) {
          return null;
        }
      }
    }
    return null;
  }

  private static long elapsed(long startedNanos) {
    return (System.nanoTime() - startedNanos) / 1_000_000L;
  }

  private static void sleep(long millis) {
    if (millis <= 0) {
      return;
    }
    try {
      Thread.sleep(millis);
    } catch (InterruptedException error) {
      Thread.currentThread().interrupt();
      throw new LokSTEPException("Retry wait was interrupted.", null, "interrupted", null, false);
    }
  }

  private record CachedResponse(
      int status,
      Map<String, java.util.List<String>> headers,
      byte[] body,
      String mediaType,
      long expiresAtMillis) {
    Response toResponse(Request request) {
      Response.Builder builder =
          new Response.Builder()
              .request(request)
              .protocol(Protocol.HTTP_1_1)
              .code(status)
              .message("OK")
              .body(
                  ResponseBody.create(body, mediaType == null ? null : MediaType.parse(mediaType)));
      headers.forEach((name, values) -> values.forEach(value -> builder.addHeader(name, value)));
      return builder.build();
    }
  }
}
