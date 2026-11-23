package io.loknuslabs.lokstep.core;

import java.util.Objects;
import okhttp3.OkHttpClient;

/** Validated SDK configuration. Timeouts are milliseconds. */
public final class LokSTEPConfig {
  public static final String DEFAULT_BASE_URL = "https://api.lokstep.com";

  private final String baseUrl;
  private final String applicationId;
  private final String apiKey;
  private final String accessToken;
  private final int timeoutMillis;
  private final boolean debug;
  private final int retries;
  private final boolean cache;
  private final int retryBaseDelayMillis;
  private final LokSTEPLogger logger;
  private final OkHttpClient httpClient;

  private LokSTEPConfig(Builder builder) {
    this.baseUrl = normalizeBaseUrl(builder.baseUrl);
    this.applicationId = required(builder.applicationId, "applicationId");
    this.apiKey = optional(builder.apiKey, "apiKey");
    this.accessToken = optional(builder.accessToken, "accessToken");
    if (builder.timeoutMillis <= 0) {
      throw new IllegalArgumentException("timeout must be a positive number of milliseconds.");
    }
    if (builder.retries < 0) {
      throw new IllegalArgumentException("retries must be a non-negative integer.");
    }
    if (builder.retryBaseDelayMillis < 0) {
      throw new IllegalArgumentException(
          "retryBaseDelayMillis must be a non-negative number of milliseconds.");
    }
    this.timeoutMillis = builder.timeoutMillis;
    this.debug = builder.debug;
    this.retries = builder.retries;
    this.cache = builder.cache;
    this.retryBaseDelayMillis = builder.retryBaseDelayMillis;
    this.httpClient = builder.httpClient;
    if (builder.logger != null) {
      this.logger = builder.logger;
    } else if (builder.debug) {
      this.logger = message -> System.err.println(message);
    } else {
      this.logger = LokSTEPLogger.noop();
    }
  }

  public static Builder builder(String applicationId) {
    return new Builder(applicationId);
  }

  public String getBaseUrl() {
    return baseUrl;
  }

  public String getApplicationId() {
    return applicationId;
  }

  public String getApiKey() {
    return apiKey;
  }

  public String getAccessToken() {
    return accessToken;
  }

  public int getTimeoutMillis() {
    return timeoutMillis;
  }

  public boolean isDebug() {
    return debug;
  }

  public int getRetries() {
    return retries;
  }

  public boolean isCache() {
    return cache;
  }

  public int getRetryBaseDelayMillis() {
    return retryBaseDelayMillis;
  }

  public LokSTEPLogger getLogger() {
    return logger;
  }

  public OkHttpClient getHttpClient() {
    return httpClient;
  }

  private static String normalizeBaseUrl(String value) {
    String baseUrl = (value == null || value.isBlank()) ? DEFAULT_BASE_URL : value.trim();
    while (baseUrl.endsWith("/")) {
      baseUrl = baseUrl.substring(0, baseUrl.length() - 1);
    }
    if (!baseUrl.startsWith("http://") && !baseUrl.startsWith("https://")) {
      throw new IllegalArgumentException("baseUrl must be an absolute http(s) URL.");
    }
    return baseUrl;
  }

  private static String required(String value, String name) {
    if (value == null || value.isBlank()) {
      throw new IllegalArgumentException(name + " is required.");
    }
    String trimmed = value.trim();
    if (trimmed.indexOf('\n') >= 0 || trimmed.indexOf('\r') >= 0) {
      throw new IllegalArgumentException(name + " contains an invalid character.");
    }
    return trimmed;
  }

  private static String optional(String value, String name) {
    if (value == null) {
      return null;
    }
    return required(value, name);
  }

  /** Builder for {@link LokSTEPConfig}. */
  public static final class Builder {
    private final String applicationId;
    private String baseUrl = DEFAULT_BASE_URL;
    private String apiKey;
    private String accessToken;
    private int timeoutMillis = 10_000;
    private boolean debug;
    private int retries = 2;
    private boolean cache;
    private int retryBaseDelayMillis = 200;
    private LokSTEPLogger logger;
    private OkHttpClient httpClient;

    private Builder(String applicationId) {
      this.applicationId = applicationId;
    }

    public Builder baseUrl(String baseUrl) {
      this.baseUrl = baseUrl;
      return this;
    }

    public Builder apiKey(String apiKey) {
      this.apiKey = apiKey;
      return this;
    }

    public Builder accessToken(String accessToken) {
      this.accessToken = accessToken;
      return this;
    }

    public Builder timeoutMillis(int timeoutMillis) {
      this.timeoutMillis = timeoutMillis;
      return this;
    }

    public Builder debug(boolean debug) {
      this.debug = debug;
      return this;
    }

    public Builder retries(int retries) {
      this.retries = retries;
      return this;
    }

    public Builder cache(boolean cache) {
      this.cache = cache;
      return this;
    }

    public Builder retryBaseDelayMillis(int retryBaseDelayMillis) {
      this.retryBaseDelayMillis = retryBaseDelayMillis;
      return this;
    }

    public Builder logger(LokSTEPLogger logger) {
      this.logger = logger;
      return this;
    }

    public Builder httpClient(OkHttpClient httpClient) {
      this.httpClient = httpClient;
      return this;
    }

    public LokSTEPConfig build() {
      return new LokSTEPConfig(this);
    }
  }

  @Override
  public String toString() {
    return "LokSTEPConfig{baseUrl="
        + baseUrl
        + ", applicationId="
        + applicationId
        + ", apiKey="
        + (apiKey == null ? "absent" : "present")
        + "}";
  }

  @Override
  public int hashCode() {
    return Objects.hash(baseUrl, applicationId);
  }
}
