package io.loknuslabs.lokstep.modules;

import io.loknuslabs.lokstep.generated.api.PaymentsApi;
import io.loknuslabs.lokstep.generated.client.ApiClient;
import io.loknuslabs.lokstep.generated.client.ApiException;
import io.loknuslabs.lokstep.generated.model.PaginatedPaymentList;

/** Payment operations generated from the Payments tag. */
public final class PaymentsModule {
  private final PaymentsApi api;

  public PaymentsModule(ApiClient client) {
    this.api = new PaymentsApi(client);
  }

  public ApiClient raw() {
    return api.getApiClient();
  }

  public PaginatedPaymentList list(
      String app, String organization, Integer page, String paymentStatus) throws ApiException {
    return api.v1PaymentsList(app, organization, page, paymentStatus);
  }
}
