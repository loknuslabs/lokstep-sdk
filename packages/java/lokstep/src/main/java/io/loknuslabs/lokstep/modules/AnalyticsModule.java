package io.loknuslabs.lokstep.modules;

import io.loknuslabs.lokstep.generated.api.StatisticsApi;
import io.loknuslabs.lokstep.generated.client.ApiClient;
import io.loknuslabs.lokstep.generated.client.ApiException;
import io.loknuslabs.lokstep.generated.model.AllStatistics;
import java.util.UUID;

/** Analytics operations generated from the Statistics tag. */
public final class AnalyticsModule {
  private final StatisticsApi api;

  public AnalyticsModule(ApiClient client) {
    this.api = new StatisticsApi(client);
  }

  public ApiClient raw() {
    return api.getApiClient();
  }

  public AllStatistics organization(String organizationId) throws ApiException {
    return api.v1AdminOrganizationsStatisticsRetrieve(UUID.fromString(organizationId));
  }
}
