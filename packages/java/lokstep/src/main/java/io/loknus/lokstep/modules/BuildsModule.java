package io.loknus.lokstep.modules;

import io.loknus.lokstep.generated.api.BuildsApi;
import io.loknus.lokstep.generated.client.ApiClient;
import io.loknus.lokstep.generated.client.ApiException;
import io.loknus.lokstep.generated.model.PaginatedBuildList;

/** Build catalog operations generated from the Builds tag. */
public final class BuildsModule {
  private final BuildsApi api;

  public BuildsModule(ApiClient client) {
    this.api = new BuildsApi(client);
  }

  public ApiClient raw() {
    return api.getApiClient();
  }

  public PaginatedBuildList list(String app, String organization, Integer page)
      throws ApiException {
    return api.v1BuildsList(app, organization, page);
  }
}
