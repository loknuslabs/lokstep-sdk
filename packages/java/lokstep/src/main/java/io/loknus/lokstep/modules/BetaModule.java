package io.loknus.lokstep.modules;

import io.loknus.lokstep.generated.api.BetaProgramApi;
import io.loknus.lokstep.generated.client.ApiClient;
import io.loknus.lokstep.generated.client.ApiException;
import io.loknus.lokstep.generated.model.PaginatedBetaProgramList;

/** Beta program operations generated from the Beta Program tag. */
public final class BetaModule {
  private final BetaProgramApi api;

  public BetaModule(ApiClient client) {
    this.api = new BetaProgramApi(client);
  }

  public ApiClient raw() {
    return api.getApiClient();
  }

  public PaginatedBetaProgramList list(String app, String organization, Integer page)
      throws ApiException {
    return api.v1BetaProgramsList(app, organization, page);
  }
}
