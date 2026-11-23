package io.loknuslabs.lokstep.modules;

import io.loknuslabs.lokstep.core.LokSTEPConfig;
import io.loknuslabs.lokstep.generated.api.LicenseApi;
import io.loknuslabs.lokstep.generated.api.LicenseKeyApi;
import io.loknuslabs.lokstep.generated.client.ApiClient;
import io.loknuslabs.lokstep.generated.client.ApiException;
import io.loknuslabs.lokstep.generated.model.LicenseBulkIssueRequest;
import io.loknuslabs.lokstep.generated.model.LicenseBulkIssueResponse;
import io.loknuslabs.lokstep.generated.model.LicenseClaimRequest;
import io.loknuslabs.lokstep.generated.model.LicenseKey;
import io.loknuslabs.lokstep.generated.model.LicenseKeyRequest;
import io.loknuslabs.lokstep.generated.model.LicenseRules;
import io.loknuslabs.lokstep.generated.model.LicenseTrialRequest;
import io.loknuslabs.lokstep.generated.model.PaginatedLicenseKeyList;
import io.loknuslabs.lokstep.generated.model.PatchedLicenseKeyAndChecksumValidateRequest;
import io.loknuslabs.lokstep.generated.model.PatchedLicenseRulesRequest;
import java.util.UUID;

/** License operations generated from the License and License Key tags. */
public final class LicensingModule {
  private final LicenseKeyApi licenseKeys;
  private final LicenseApi license;
  private final String applicationId;

  public LicensingModule(ApiClient client, LokSTEPConfig config) {
    this.licenseKeys = new LicenseKeyApi(client);
    this.license = new LicenseApi(client);
    this.applicationId = config.getApplicationId();
  }

  public ApiClient raw() {
    return licenseKeys.getApiClient();
  }

  public PaginatedLicenseKeyList list(String app, String organization, Integer page)
      throws ApiException {
    return licenseKeys
        .getApiClient()
        .<PaginatedLicenseKeyList>execute(
            licenseKeys.v1LicensesListCall(app, organization, page, null),
            PaginatedLicenseKeyList.class)
        .getData();
  }

  /**
   * Creates one license without a payment. The request needs {@code user} or {@code
   * recipientEmail}. Org owners and admins only.
   */
  public LicenseKey issue(LicenseKeyRequest body) throws ApiException {
    return licenseKeys.v1LicensesCreate(body, null, null);
  }

  /**
   * Issues many licenses without a payment, to {@code recipients} or as {@code count} unassigned
   * keys. {@code app} defaults to the configured application. Org owners and admins only.
   */
  public LicenseBulkIssueResponse issueBulk(LicenseBulkIssueRequest body) throws ApiException {
    if (body.getApp() == null) {
      body.app(UUID.fromString(applicationId));
    }
    return licenseKeys.v1LicensesBulkCreate(body);
  }

  /** Attaches a key that was issued to your email address before you had an account. */
  public LicenseKey claim(String key) throws ApiException {
    return licenseKeys.v1LicensesClaimCreate(new LicenseClaimRequest().key(key));
  }

  /** Starts the self-service free trial of an app ({@code null} for the configured one). */
  public LicenseKey startTrial(String app) throws ApiException {
    return licenseKeys.v1LicensesTrialCreate(
        new LicenseTrialRequest().app(UUID.fromString(app == null ? applicationId : app)));
  }

  /** Reads the license rules, including free-trial settings. Org owners and admins only. */
  public LicenseRules getRules(String app) throws ApiException {
    return licenseKeys.v1AppsLicenseRulesRetrieve(
        UUID.fromString(app == null ? applicationId : app));
  }

  public LicenseRules updateRules(String app, PatchedLicenseRulesRequest body) throws ApiException {
    return licenseKeys.v1AppsLicenseRulesPartialUpdate(
        UUID.fromString(app == null ? applicationId : app), body);
  }

  public void validate(PatchedLicenseKeyAndChecksumValidateRequest body) throws ApiException {
    license.v1LicenseValidatePartialUpdate(body);
  }
}
