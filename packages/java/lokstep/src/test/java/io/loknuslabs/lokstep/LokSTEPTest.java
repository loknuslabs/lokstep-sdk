package io.loknuslabs.lokstep;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import io.loknuslabs.lokstep.core.LokSTEPConfig;
import io.loknuslabs.lokstep.core.LokSTEPException;
import io.loknuslabs.lokstep.core.LokSTEPLogger;
import io.loknuslabs.lokstep.core.RegistrationClosedException;
import io.loknuslabs.lokstep.generated.api.BetaFeedbackApi;
import io.loknuslabs.lokstep.generated.api.DiscoverTestimonialApi;
import io.loknuslabs.lokstep.generated.api.FeatureRequestApi;
import io.loknuslabs.lokstep.generated.api.FeedbackItemApi;
import io.loknuslabs.lokstep.generated.api.SupportTicketApi;
import io.loknuslabs.lokstep.generated.model.BetaFeedback;
import io.loknuslabs.lokstep.generated.model.BetaFeedbackRequest;
import io.loknuslabs.lokstep.generated.model.FeatureRequest;
import io.loknuslabs.lokstep.generated.model.FeatureRequestRequest;
import io.loknuslabs.lokstep.generated.model.FeedbackItemRequest;
import io.loknuslabs.lokstep.generated.model.RegisterUserRequest;
import io.loknuslabs.lokstep.generated.model.RegistrationStatus;
import io.loknuslabs.lokstep.generated.model.SupportTicketRequest;
import io.loknuslabs.lokstep.generated.model.TestimonialRequest;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.OffsetDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.TimeUnit;
import okhttp3.mockwebserver.MockResponse;
import okhttp3.mockwebserver.MockWebServer;
import okhttp3.mockwebserver.RecordedRequest;
import okhttp3.mockwebserver.SocketPolicy;
import org.junit.jupiter.api.Test;

class LokSTEPTest {
  private static final String APP_ID = "11111111-1111-1111-1111-111111111111";

  @Test
  void callsTheHostedApiByDefault() {
    assertEquals("https://api.lokstep.net", LokSTEPConfig.builder(APP_ID).build().getBaseUrl());
  }

  @Test
  void acceptsFieldsThatANewerApiAdds() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"count\":0,\"results\":[],\"added_later\":\"x\"}"));
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID))) {
        var page = lokstep.publicApi().testimonials().list(null);
        assertEquals(0, page.getCount());
        assertEquals("x", page.getAdditionalProperty("added_later"));
      }
    }
  }

  @Test
  void rejectsInvalidConfiguration() {
    assertThrows(IllegalArgumentException.class, () -> LokSTEPConfig.builder("  ").build());
    assertThrows(
        IllegalArgumentException.class,
        () -> LokSTEPConfig.builder(APP_ID).baseUrl("ftp://example.com").build());
    assertThrows(
        IllegalArgumentException.class,
        () -> LokSTEPConfig.builder(APP_ID).timeoutMillis(0).build());
  }

  @Test
  void listsTestimonialsWithoutCredentials() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"count\":0,\"results\":[]}"));
      server.start();
      try (LokSTEP lokstep =
          client(server, LokSTEPConfig.builder(APP_ID).apiKey("lk_prefix.secret"))) {
        assertEquals(0, lokstep.publicApi().testimonials().list(null).getCount());
      }
      RecordedRequest request = server.takeRequest();
      assertNull(request.getHeader("Authorization"));
      assertTrue(request.getPath().contains("app=" + APP_ID));
      assertEquals("lokstep-sdk-java/1.7.0", request.getHeader("User-Agent"));
    }
  }

  @Test
  void prefersApiKeyAndNormalizesErrors() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(
          json("{\"detail\":\"License not found\",\"traceback\":\"Traceback (most recent call last):\\n  File \\\"app.py\\\"\"}")
              .setResponseCode(404)
              .setHeader("X-Request-Id", "req-1"));
      server.start();
      try (LokSTEP lokstep =
          client(
              server,
              LokSTEPConfig.builder(APP_ID).apiKey("lk_prefix.secret").accessToken("jwt-token"))) {
        LokSTEPException error =
            assertThrows(LokSTEPException.class, () -> lokstep.builds().list(null, null, null));
        assertEquals(404, error.getStatus());
        assertEquals("License not found", error.getMessage());
        assertEquals("req-1", error.getRequestId());
        assertTrue(!error.getMessage().contains("Traceback"));
      }
      assertEquals("Api-Key lk_prefix.secret", server.takeRequest().getHeader("Authorization"));
    }
  }

  @Test
  void requiresCredentialsForAuthenticatedModules() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID))) {
        LokSTEPException error =
            assertThrows(LokSTEPException.class, () -> lokstep.feedback().list(null));
        assertEquals("authentication_required", error.getCode());
      }
      assertEquals(0, server.getRequestCount());
    }
  }

  @Test
  void retriesRateLimitsForGetRequestsOnly() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(
          json("{\"detail\":\"slow down\"}").setResponseCode(429).setHeader("Retry-After", "0"));
      server.enqueue(json("{\"count\":0,\"results\":[]}"));
      server.start();
      try (LokSTEP lokstep =
          client(
              server,
              LokSTEPConfig.builder(APP_ID)
                  .apiKey("lk_prefix.secret")
                  .retries(1)
                  .retryBaseDelayMillis(0))) {
        lokstep.builds().list(null, null, null);
      }
      assertEquals(2, server.getRequestCount());
    }
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"detail\":\"unavailable\"}").setResponseCode(503));
      server.start();
      try (LokSTEP lokstep =
          client(
              server,
              LokSTEPConfig.builder(APP_ID)
                  .apiKey("lk_prefix.secret")
                  .retries(2)
                  .retryBaseDelayMillis(0))) {
        LokSTEPException error =
            assertThrows(
                LokSTEPException.class,
                () -> lokstep.licensing().claim("00000000-0000-4000-8000-000000000000"));
        assertEquals(503, error.getStatus());
      }
      assertEquals(1, server.getRequestCount());
      assertEquals("Api-Key lk_prefix.secret", server.takeRequest().getHeader("Authorization"));
    }
  }

  @Test
  void unsupportedPublicModulesAndLoggingAndCache() throws Exception {
    LokSTEP offline =
        new LokSTEP(
            LokSTEPConfig.builder(APP_ID).baseUrl("https://api.example.com").retries(0).build());
    LokSTEPException unsupported =
        assertThrows(LokSTEPException.class, () -> offline.publicApi().pricing().list());
    assertEquals("unsupported", unsupported.getCode());
    assertTrue(unsupported.getMessage().contains("OpenAPI contract"));
    assertThrows(LokSTEPException.class, () -> offline.publicApi().features().get());
    assertThrows(LokSTEPException.class, () -> offline.publicApi().announcements().list());
    offline.close();

    List<String> lines = new ArrayList<>();
    LokSTEPLogger logger = lines::add;
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"count\":0,\"results\":[]}"));
      server.start();
      try (LokSTEP lokstep =
          client(server, LokSTEPConfig.builder(APP_ID).apiKey("lk_prefix.secret").logger(logger))) {
        lokstep.builds().list(null, null, null);
      }
    }
    String logged = String.join("\n", lines);
    assertTrue(!logged.contains("lk_prefix.secret"));
    assertTrue(logged.contains("/api/v1/builds/"));

    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"count\":0,\"results\":[]}").setHeader("Cache-Control", "max-age=60"));
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID).cache(true))) {
        lokstep.publicApi().testimonials().list(null);
        lokstep.publicApi().testimonials().list(null);
      }
      assertEquals(1, server.getRequestCount());
    }
  }

  @Test
  void reportsTimeouts() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(new MockResponse().setSocketPolicy(SocketPolicy.NO_RESPONSE));
      server.start();
      try (LokSTEP lokstep =
          client(server, LokSTEPConfig.builder(APP_ID).timeoutMillis(200).retries(0))) {
        LokSTEPException error =
            assertThrows(
                LokSTEPException.class, () -> lokstep.publicApi().products().list(null, null));
        assertEquals("timeout", error.getCode());
        assertTrue(error.isRetryable());
      }
    }
  }

  private static final String LICENSE_JSON =
      "{\"key\":\"k\",\"app\":\""
          + APP_ID
          + "\",\"is_unclaimed\":false,"
          + "\"created_at\":\"2026-01-01T00:00:00Z\",\"terms_pending\":false,\"activations\":[]}";

  @Test
  void publicDownloadsRequestLatestBuildsWithoutCredentials() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"count\":0,\"results\":[]}"));
      server.enqueue(json("{\"count\":0,\"results\":[]}"));
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID).accessToken("jwt"))) {
        lokstep.publicApi().downloads().list(null, "windows", null, null);
        lokstep.publicApi().changelog().list("client", null, null, 5);
      }
      okhttp3.mockwebserver.RecordedRequest downloads = server.takeRequest();
      assertTrue(downloads.getPath().startsWith("/api/v1/public/builds/?"));
      assertTrue(downloads.getPath().contains("app=" + APP_ID));
      assertTrue(downloads.getPath().contains("latest=true"));
      assertTrue(downloads.getPath().contains("platform=windows"));
      assertNull(downloads.getHeader("Authorization"));
      okhttp3.mockwebserver.RecordedRequest changelog = server.takeRequest();
      assertTrue(!changelog.getPath().contains("latest"));
      assertTrue(changelog.getPath().contains("component=client"));
      assertTrue(changelog.getPath().contains("page_size=5"));
    }
  }

  @Test
  void questionsAndPostsByCategory() throws Exception {
    String category = "11111111-1111-4111-8111-111111111111";
    try (MockWebServer server = new MockWebServer()) {
      for (int i = 0; i < 3; i++) {
        server.enqueue(json("{\"count\":0,\"results\":[]}"));
      }
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID).accessToken("jwt"))) {
        lokstep.publicApi().faq().categories(null);
        lokstep.publicApi().faq().listByCategory(category, null);
        lokstep.publicApi().blog().list(null);
      }
      String base = "/api/v1/public/discover/";
      assertEquals(base + "faq-categories/?app=" + APP_ID, server.takeRequest().getPath());
      assertTrue(server.takeRequest().getPath().contains("category=" + category));
      assertEquals(base + "blog-posts/?app=" + APP_ID, server.takeRequest().getPath());
    }
  }

  @Test
  void startTrialPostsTheConfiguredApp() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json(LICENSE_JSON).setResponseCode(201));
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID).accessToken("jwt"))) {
        lokstep.licensing().startTrial(null);
      }
      okhttp3.mockwebserver.RecordedRequest request = server.takeRequest();
      assertEquals("POST", request.getMethod());
      assertEquals("/api/v1/licenses/trial/", request.getPath());
      assertTrue(request.getBody().readUtf8().contains(APP_ID));
      assertEquals("Bearer jwt", request.getHeader("Authorization"));
    }
  }

  @Test
  void bulkIssueDefaultsToTheConfiguredApp() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"count\":0,\"results\":[]}").setResponseCode(201));
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID).accessToken("jwt"))) {
        lokstep
            .licensing()
            .issueBulk(
                new io.loknuslabs.lokstep.generated.model.LicenseBulkIssueRequest()
                    .licenseType(io.loknuslabs.lokstep.generated.model.LicenseTypeEnum.BETA)
                    .addRecipientsItem("a@example.com"));
      }
      okhttp3.mockwebserver.RecordedRequest request = server.takeRequest();
      assertEquals("/api/v1/licenses/bulk/", request.getPath());
      String body = request.getBody().readUtf8();
      assertTrue(body.contains(APP_ID));
      assertTrue(body.contains("a@example.com"));
      assertTrue(body.contains("\"beta\""));
    }
  }

  @Test
  void updateReleaseNotesPatchesByVersion() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("[]"));
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID).accessToken("jwt"))) {
        lokstep
            .builds()
            .updateReleaseNotes(
                null,
                "2.0.0",
                io.loknuslabs.lokstep.generated.model.ComponentEnum.CLIENT,
                "Fixes",
                null);
      }
      okhttp3.mockwebserver.RecordedRequest request = server.takeRequest();
      assertEquals("PATCH", request.getMethod());
      assertEquals("/api/v1/builds/release-notes/", request.getPath());
      String body = request.getBody().readUtf8();
      assertTrue(body.contains("\"version_number\":\"2.0.0\""));
      assertTrue(body.contains("\"release_notes\":\"Fixes\""));
    }
  }

  private static final String CLOSED_JSON =
      "{\"detail\":\"This application is not accepting registrations yet.\","
          + "\"code\":\"registration_closed\",\"registration_mode\":\"private\"}";

  @Test
  void registrationStatusReadsTheConfiguredAppWithoutCredentials() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(
          json(
              "{\"app\":\""
                  + APP_ID
                  + "\",\"mode\":\"beta\",\"accepting_registration\":false,"
                  + "\"requires_invitation\":true,\"beta_full\":false,\"message\":\"Invite only.\"}"));
      server.start();
      try (LokSTEP lokstep =
          client(server, LokSTEPConfig.builder(APP_ID).apiKey("lk_prefix.secret"))) {
        RegistrationStatus status = lokstep.registration().status(null);
        assertEquals("beta", status.getMode());
        assertTrue(status.getRequiresInvitation());
        assertFalse(status.getAcceptingRegistration());
      }
      RecordedRequest request = server.takeRequest();
      assertEquals("GET", request.getMethod());
      assertEquals("/api/v1/public/apps/" + APP_ID + "/registration/", request.getPath());
      assertNull(request.getHeader("Authorization"));
    }
  }

  @Test
  void registerIsAnonymousAndScopedToTheConfiguredApp() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"message\":\"ok\"}").setResponseCode(202));
      server.start();
      try (LokSTEP lokstep =
          client(server, LokSTEPConfig.builder(APP_ID).apiKey("lk_prefix.secret"))) {
        assertEquals(
            "ok",
            lokstep
                .registration()
                .register(
                    new RegisterUserRequest()
                        .email("a@example.com")
                        .password("ValidPass123!")
                        .invitationToken("tok"))
                .getMessage());
      }
      RecordedRequest request = server.takeRequest();
      assertEquals("POST", request.getMethod());
      assertEquals("/api/v1/user/register/", request.getPath());
      assertNull(request.getHeader("Authorization"));
      String body = request.getBody().readUtf8();
      assertTrue(body.contains("\"app\":\"" + APP_ID + "\""));
      assertTrue(body.contains("\"invitation_token\":\"tok\""));
    }
  }

  @Test
  void registerWorksWithoutAnyCredentials() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"message\":\"ok\"}").setResponseCode(202));
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID))) {
        lokstep
            .registration()
            .register(new RegisterUserRequest().email("a@example.com").password("x"));
      }
      assertEquals(1, server.getRequestCount());
    }
  }

  @Test
  void privateApplicationThrowsRegistrationClosedException() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json(CLOSED_JSON).setResponseCode(403).setHeader("X-Request-Id", "req-9"));
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID))) {
        RegistrationClosedException error =
            assertThrows(
                RegistrationClosedException.class,
                () ->
                    lokstep
                        .registration()
                        .register(new RegisterUserRequest().email("a@example.com").password("x")));
        assertEquals(403, error.getStatus());
        assertEquals("registration_closed", error.getCode());
        assertEquals("private", error.getRegistrationMode());
        assertEquals("req-9", error.getRequestId());
        assertFalse(error.isRetryable());
        assertEquals("This application is not accepting registrations yet.", error.getMessage());
      }
    }
  }

  @Test
  void otherForbiddenResponsesAreNotRegistrationClosed() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"detail\":\"Nope.\"}").setResponseCode(403));
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID))) {
        LokSTEPException error =
            assertThrows(
                LokSTEPException.class,
                () ->
                    lokstep
                        .registration()
                        .register(new RegisterUserRequest().email("a@example.com").password("x")));
        assertFalse(error instanceof RegistrationClosedException);
      }
    }
  }

  @Test
  void listsApplicationAuditLogsForConfiguredApp() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json("{\"count\":0,\"results\":[]}"));
      server.start();
      try (LokSTEP lokstep =
          client(server, LokSTEPConfig.builder(APP_ID).accessToken("jwt-token"))) {
        assertEquals(0, lokstep.audit().forApp(null, null).getCount());
      }
      RecordedRequest request = server.takeRequest();
      assertEquals("/api/v1/apps/" + APP_ID + "/audit-logs/", request.getPath());
      assertEquals("Bearer jwt-token", request.getHeader("Authorization"));
    }
  }

  @Test
  void grantsAnApplicationRoleByEmail() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(
          json("{\"message\":\"Access granted or invitation sent.\"}").setResponseCode(202));
      server.start();
      try (LokSTEP lokstep =
          client(server, LokSTEPConfig.builder(APP_ID).accessToken("jwt-token"))) {
        lokstep
            .appMembers()
            .grant(
                new io.loknuslabs.lokstep.generated.model.AppMemberCreateRequest()
                    .email("dev@example.com")
                    .role(io.loknuslabs.lokstep.generated.model.Role8eaEnum.DEVELOPER),
                null);
      }
      RecordedRequest request = server.takeRequest();
      assertEquals("POST", request.getMethod());
      assertTrue(request.getPath().startsWith("/api/v1/apps/" + APP_ID + "/members/"));
      assertTrue(request.getBody().readUtf8().contains("dev@example.com"));
    }
  }

  @Test
  void createsReturnTheCreatedObject() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      for (String name :
          List.of(
              "feature_request", "beta_feedback", "feedback_item", "support_ticket", "review")) {
        server.enqueue(json(example(name + "_created")).setResponseCode(201));
      }
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID).accessToken("jwt"))) {
        FeatureRequest feature =
            new FeatureRequestApi(lokstep.raw())
                .v1FeatureRequestsCreate(
                    new FeatureRequestRequest()
                        .title("Dark mode support")
                        .description("Please")
                        .app(UUID.fromString(APP_ID)),
                    null);
        assertEquals("Dark mode support", feature.getTitle());
        assertEquals("Tess", feature.getUser().getFirstName());
        assertEquals("ui", feature.getTags().get(0).getName());
        assertEquals(
            OffsetDateTime.parse(createdAt("feature_request_created") + "Z"),
            feature.getCreatedAt());

        BetaFeedback report =
            new BetaFeedbackApi(lokstep.raw())
                .v1BetaTesterFeedbackCreate(
                    new BetaFeedbackRequest()
                        .title("UI glitch")
                        .description("Toggle")
                        .betaProgram(UUID.fromString(APP_ID)),
                    null,
                    null);
        assertEquals("UI glitch on settings page", report.getTitle());
        assertEquals("1.0.0", ((Map<?, ?>) report.getBuild()).get("version_number"));

        assertEquals(
            "Add keyboard shortcuts",
            new FeedbackItemApi(lokstep.raw())
                .v1FeedbackItemsCreate(
                    new FeedbackItemRequest().title("Shortcuts").description("Please"), null)
                .getTitle());
        assertEquals(
            "Login issue",
            new SupportTicketApi(lokstep.raw())
                .v1SupportTicketsCreate(
                    new SupportTicketRequest().user(1).title("Login").description("Broken"), null)
                .getTitle());
        assertEquals(
            "Tess",
            new DiscoverTestimonialApi(lokstep.raw())
                .v1MyDiscoverTestimonialsCreate(
                    APP_ID,
                    new TestimonialRequest()
                        .app(UUID.fromString(APP_ID))
                        .title("Great")
                        .content("Works"),
                    null)
                .getUser()
                .getFirstName());
      }
      String body = server.takeRequest().getBody().readUtf8();
      assertTrue(body.contains("\"app\":\"" + APP_ID + "\""));
    }
  }

  @Test
  void listsReadDatesWithoutAnOffsetAsUtc() throws Exception {
    try (MockWebServer server = new MockWebServer()) {
      server.enqueue(json(example("public_build_list")));
      server.enqueue(json(example("feedback_item_list")));
      server.start();
      try (LokSTEP lokstep = client(server, LokSTEPConfig.builder(APP_ID).accessToken("jwt"))) {
        assertEquals(
            0,
            lokstep
                .publicApi()
                .changelog()
                .list(null, null, null, null)
                .getResults()
                .get(0)
                .getReleasedAt()
                .getOffset()
                .getTotalSeconds());
        assertEquals(1, lokstep.feedback().list(null).getResults().size());
      }
    }
  }

  /** A real API response. See openapi/examples/README.md. */
  private static String example(String name) throws Exception {
    return Files.readString(Path.of("../../../openapi/examples", name + ".json"));
  }

  private static String createdAt(String name) throws Exception {
    return example(name).split("\"created_at\": \"")[1].split("\"")[0];
  }

  private static LokSTEP client(MockWebServer server, LokSTEPConfig.Builder builder) {
    String baseUrl = server.url("/").toString();
    if (baseUrl.endsWith("/")) {
      baseUrl = baseUrl.substring(0, baseUrl.length() - 1);
    }
    return new LokSTEP(builder.baseUrl(baseUrl).build());
  }

  private static MockResponse json(String body) {
    return new MockResponse()
        .setHeader("Content-Type", "application/json")
        .setBody(body)
        .setBodyDelay(0, TimeUnit.MILLISECONDS);
  }
}
