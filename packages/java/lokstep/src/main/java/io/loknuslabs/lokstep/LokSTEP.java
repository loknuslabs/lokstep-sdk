package io.loknuslabs.lokstep;

import io.loknuslabs.lokstep.core.LokSTEPConfig;
import io.loknuslabs.lokstep.core.LokSTEPException;
import io.loknuslabs.lokstep.generated.client.ApiClient;
import io.loknuslabs.lokstep.generated.client.ApiException;
import io.loknuslabs.lokstep.generated.client.JSON;
import io.loknuslabs.lokstep.modules.AnalyticsModule;
import io.loknuslabs.lokstep.modules.AppMembersModule;
import io.loknuslabs.lokstep.modules.AuditModule;
import io.loknuslabs.lokstep.modules.BetaModule;
import io.loknuslabs.lokstep.modules.BuildsModule;
import io.loknuslabs.lokstep.modules.FeedbackModule;
import io.loknuslabs.lokstep.modules.LicensingModule;
import io.loknuslabs.lokstep.modules.PaymentsModule;
import io.loknuslabs.lokstep.modules.PublicApi;
import io.loknuslabs.lokstep.modules.RegistrationModule;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeFormatterBuilder;
import java.time.temporal.ChronoField;
import java.util.concurrent.TimeUnit;
import okhttp3.OkHttpClient;

/** Handwritten LokSTEP client. Call {@link #publicApi()} for unauthenticated content. */
public final class LokSTEP implements AutoCloseable {
  /**
   * The API sends UTC dates without an offset, such as {@code 2026-12-22T21:26:27.605718}. The
   * generated client only accepts dates with one, so a missing offset is read as UTC.
   */
  private static final DateTimeFormatter API_DATE_TIME =
      new DateTimeFormatterBuilder()
          .append(DateTimeFormatter.ISO_LOCAL_DATE_TIME)
          .optionalStart()
          .appendOffsetId()
          .optionalEnd()
          .parseDefaulting(ChronoField.OFFSET_SECONDS, 0)
          .toFormatter();

  static {
    JSON.setOffsetDateTimeFormat(API_DATE_TIME);
  }

  private final LokSTEPConfig config;
  private final ApiClient apiClient;
  private final PublicApi publicApi;
  private final RegistrationModule registration;
  private final LicensingModule licensing;
  private final BuildsModule builds;
  private final PaymentsModule payments;
  private final BetaModule beta;
  private final FeedbackModule feedback;
  private final AnalyticsModule analytics;
  private final AuditModule audit;
  private final AppMembersModule appMembers;

  public LokSTEP(LokSTEPConfig config) {
    if (config == null) {
      throw new LokSTEPException("configuration is required.", null, "configuration", null, false);
    }
    this.config = config;
    OkHttpClient.Builder http =
        config.getHttpClient() == null
            ? new OkHttpClient.Builder()
            : config.getHttpClient().newBuilder();
    http.addInterceptor(new io.loknuslabs.lokstep.core.LokSTEPInterceptor(config))
        .connectTimeout(config.getTimeoutMillis(), TimeUnit.MILLISECONDS)
        .readTimeout(config.getTimeoutMillis(), TimeUnit.MILLISECONDS)
        .writeTimeout(config.getTimeoutMillis(), TimeUnit.MILLISECONDS);
    this.apiClient = new ApiClient(http.build());
    this.apiClient.setBasePath(config.getBaseUrl());
    this.publicApi = new PublicApi(apiClient, config);
    this.registration = new RegistrationModule(apiClient, config);
    this.licensing = new LicensingModule(apiClient, config);
    this.builds = new BuildsModule(apiClient, config);
    this.payments = new PaymentsModule(apiClient);
    this.beta = new BetaModule(apiClient);
    this.feedback = new FeedbackModule(apiClient);
    this.analytics = new AnalyticsModule(apiClient);
    this.audit = new AuditModule(apiClient, config);
    this.appMembers = new AppMembersModule(apiClient, config);
  }

  public LokSTEPConfig getConfig() {
    return config;
  }

  /** Generated API client. Public paths do not receive credentials. */
  public ApiClient raw() {
    return apiClient;
  }

  public PublicApi publicApi() {
    return publicApi;
  }

  public RegistrationModule registration() {
    return registration;
  }

  public LicensingModule licensing() {
    return licensing;
  }

  public BuildsModule builds() {
    return builds;
  }

  public PaymentsModule payments() {
    return payments;
  }

  public BetaModule beta() {
    return beta;
  }

  public FeedbackModule feedback() {
    return feedback;
  }

  public AnalyticsModule analytics() {
    return analytics;
  }

  public AuditModule audit() {
    return audit;
  }

  public AppMembersModule appMembers() {
    return appMembers;
  }

  @Override
  public void close() {
    apiClient.getHttpClient().dispatcher().executorService().shutdown();
    apiClient.getHttpClient().connectionPool().evictAll();
  }

  /** Checked exception alias so callers can handle generated client failures. */
  public static ApiException apiException(String message) {
    return new ApiException(message);
  }
}
