package io.loknuslabs.lokstep.modules;

import io.loknuslabs.lokstep.core.LokSTEPConfig;
import io.loknuslabs.lokstep.generated.api.AppMembersApi;
import io.loknuslabs.lokstep.generated.api.UserApi;
import io.loknuslabs.lokstep.generated.client.ApiClient;
import io.loknuslabs.lokstep.generated.client.ApiException;
import io.loknuslabs.lokstep.generated.model.AppMember;
import io.loknuslabs.lokstep.generated.model.AppMemberAccepted;
import io.loknuslabs.lokstep.generated.model.AppMemberBulkCreateRequest;
import io.loknuslabs.lokstep.generated.model.AppMemberCreateRequest;
import io.loknuslabs.lokstep.generated.model.PaginatedAppMemberList;
import io.loknuslabs.lokstep.generated.model.PatchedAppMemberUpdateRequest;
import io.loknuslabs.lokstep.generated.model.UserEntitlements;
import java.util.UUID;

/**
 * Application roles. Granting by email sends an invitation, and the person gets the role when they
 * accept. It always returns the same acknowledgement, whether or not the address has an account.
 */
public final class AppMembersModule {
  private final AppMembersApi members;
  private final UserApi users;
  private final String applicationId;

  public AppMembersModule(ApiClient client, LokSTEPConfig config) {
    this.members = new AppMembersApi(client);
    this.users = new UserApi(client);
    this.applicationId = config.getApplicationId();
  }

  public ApiClient raw() {
    return members.getApiClient();
  }

  private UUID appId(String app) {
    return UUID.fromString(app == null ? applicationId : app);
  }

  public PaginatedAppMemberList list(String app, Integer page) throws ApiException {
    return members.v1AppsMembersList(appId(app), page);
  }

  public AppMemberAccepted grant(AppMemberCreateRequest body, String app) throws ApiException {
    return members
        .getApiClient()
        .<AppMemberAccepted>execute(
            members.v1AppsMembersCreateCall(appId(app), body, null, null), AppMemberAccepted.class)
        .getData();
  }

  public AppMemberAccepted bulkGrant(AppMemberBulkCreateRequest body, String app)
      throws ApiException {
    return members.v1AppsMembersBulkCreate(appId(app), body);
  }

  public AppMember update(String id, PatchedAppMemberUpdateRequest body, String app)
      throws ApiException {
    return members.v1AppsMembersPartialUpdate(appId(app), UUID.fromString(id), body);
  }

  public AppMember remove(String id, String app) throws ApiException {
    return members.v1AppsMembersDestroy(appId(app), UUID.fromString(id));
  }

  /** Effective application roles and capabilities for the signed-in user. */
  public UserEntitlements entitlements(String organization, String app) throws ApiException {
    return users.v1UserEntitlementsRetrieve(
        app == null ? null : UUID.fromString(app),
        null,
        organization == null ? null : UUID.fromString(organization));
  }
}
