package io.loknus.lokstep.modules;

import io.loknus.lokstep.generated.api.LicenseApi;
import io.loknus.lokstep.generated.api.LicenseKeyApi;
import io.loknus.lokstep.generated.client.ApiClient;
import io.loknus.lokstep.generated.client.ApiException;
import io.loknus.lokstep.generated.model.PaginatedLicenseKeyList;
import io.loknus.lokstep.generated.model.PatchedLicenseKeyAndChecksumValidateRequest;

/** License operations generated from the License and License Key tags. */
public final class LicensingModule {
  private final LicenseKeyApi licenseKeys;
  private final LicenseApi license;

  public LicensingModule(ApiClient client) {
    this.licenseKeys = new LicenseKeyApi(client);
    this.license = new LicenseApi(client);
  }

  public ApiClient raw() {
    return licenseKeys.getApiClient();
  }

  public PaginatedLicenseKeyList list(String app, String organization, Integer page)
      throws ApiException {
    return licenseKeys.v1LicensesList(app, organization, page);
  }

  public void validate(PatchedLicenseKeyAndChecksumValidateRequest body) throws ApiException {
    license.v1LicenseValidatePartialUpdate(body);
  }
}
