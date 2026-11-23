package io.loknuslabs.lokstep.modules;

import io.loknuslabs.lokstep.core.LokSTEPConfig;
import io.loknuslabs.lokstep.generated.api.ApplicationsApi;
import io.loknuslabs.lokstep.generated.api.UserApi;
import io.loknuslabs.lokstep.generated.client.ApiClient;
import io.loknuslabs.lokstep.generated.client.ApiException;
import io.loknuslabs.lokstep.generated.model.RegisterUserRequest;
import io.loknuslabs.lokstep.generated.model.RegistrationAccepted;
import io.loknuslabs.lokstep.generated.model.RegistrationStatus;
import java.util.UUID;

/**
 * Per-application registration.
 *
 * <p>The application administrator decides whether registration is closed ({@code private}),
 * invite-only ({@code beta}) or open ({@code public}) from LokSTEP, so an application never needs a
 * code change to open up. Registration is always sent anonymously, scoped to the configured
 * application id. The mode only protects flows that declare the application, so applications that
 * need hard enforcement should also check access on their side.
 */
public final class RegistrationModule {
  private final ApplicationsApi applications;
  private final UserApi users;
  private final String applicationId;

  public RegistrationModule(ApiClient client, LokSTEPConfig config) {
    this.applications = new ApplicationsApi(client);
    this.users = new UserApi(client);
    this.applicationId = config.getApplicationId();
  }

  public ApiClient raw() {
    return applications.getApiClient();
  }

  /**
   * Whether and how people can register ({@code null} for the configured app). Call this first to
   * hide or replace a signup form.
   */
  public RegistrationStatus status(String app) throws ApiException {
    return applications.v1PublicAppsRegistrationRetrieve(
        UUID.fromString(app == null ? applicationId : app));
  }

  /**
   * Registers a user. {@code app} defaults to the configured application. Set {@code
   * invitationToken} from the invitation email for a beta application.
   *
   * <p>A private application throws {@link io.loknuslabs.lokstep.core.RegistrationClosedException}.
   * Every other beta caller receives the same acknowledgement as a success, so check {@link
   * #status(String)} first to tell users the beta is invite-only.
   */
  public RegistrationAccepted register(RegisterUserRequest body) throws ApiException {
    if (body.getApp() == null) {
      body.app(UUID.fromString(applicationId));
    }
    // The generated method declares the staff-only 201 body as its return type, but anonymous
    // callers always receive the 202 acknowledgement, so read that instead.
    okhttp3.Call call = users.v1UserRegisterCreateCall(body, null);
    return users
        .getApiClient()
        .<RegistrationAccepted>execute(call, RegistrationAccepted.class)
        .getData();
  }
}
