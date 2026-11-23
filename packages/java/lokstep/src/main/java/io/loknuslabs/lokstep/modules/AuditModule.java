package io.loknuslabs.lokstep.modules;

import io.loknuslabs.lokstep.core.LokSTEPConfig;
import io.loknuslabs.lokstep.generated.api.AuditApi;
import io.loknuslabs.lokstep.generated.client.ApiClient;
import io.loknuslabs.lokstep.generated.client.ApiException;
import io.loknuslabs.lokstep.generated.model.AuditEventCatalog;
import io.loknuslabs.lokstep.generated.model.PaginatedScopedLogEntryList;
import java.util.List;
import java.util.UUID;

/** Scoped audit trail. Application admins read application events; staff read platform events. */
public final class AuditModule {
  private final AuditApi audit;
  private final String applicationId;

  public AuditModule(ApiClient client, LokSTEPConfig config) {
    this.audit = new AuditApi(client);
    this.applicationId = config.getApplicationId();
  }

  public ApiClient raw() {
    return audit.getApiClient();
  }

  /** Application-scope events ({@code null} for the configured application). App admins only. */
  public PaginatedScopedLogEntryList forApp(String app, Integer page) throws ApiException {
    return audit.v1AppsAuditLogsList(UUID.fromString(app == null ? applicationId : app), page);
  }

  public List<AuditEventCatalog> events(String app) throws ApiException {
    return audit.v1AppsAuditLogsEventsRetrieve(UUID.fromString(app == null ? applicationId : app));
  }

  /** Organization-scope events. Organization owners and admins only. */
  public PaginatedScopedLogEntryList forOrganization(String organizationId, Integer page)
      throws ApiException {
    return audit.v1OrganizationsAuditLogsList(UUID.fromString(organizationId), page);
  }

  /** Platform-scope events. Staff only. */
  public PaginatedScopedLogEntryList platform(Integer page) throws ApiException {
    return audit.v1AdminAuditLogsList(page);
  }
}
