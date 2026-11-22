package io.loknus.lokstep.modules;

import io.loknus.lokstep.generated.api.FeedbackItemApi;
import io.loknus.lokstep.generated.client.ApiClient;
import io.loknus.lokstep.generated.client.ApiException;
import io.loknus.lokstep.generated.model.PaginatedFeedbackItemListList;

/** Feedback operations generated from the Feedback Item tag. */
public final class FeedbackModule {
  private final FeedbackItemApi api;

  public FeedbackModule(ApiClient client) {
    this.api = new FeedbackItemApi(client);
  }

  public ApiClient raw() {
    return api.getApiClient();
  }

  public PaginatedFeedbackItemListList list(Integer page) throws ApiException {
    return api.v1FeedbackItemsList(page);
  }
}
