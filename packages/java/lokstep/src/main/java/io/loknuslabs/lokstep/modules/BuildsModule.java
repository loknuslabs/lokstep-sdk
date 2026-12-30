package io.loknuslabs.lokstep.modules;

import io.loknuslabs.lokstep.core.LokSTEPConfig;
import io.loknuslabs.lokstep.generated.api.BuildsApi;
import io.loknuslabs.lokstep.generated.client.ApiClient;
import io.loknuslabs.lokstep.generated.client.ApiException;
import io.loknuslabs.lokstep.generated.model.Build;
import io.loknuslabs.lokstep.generated.model.ComponentEnum;
import io.loknuslabs.lokstep.generated.model.PaginatedBuildList;
import io.loknuslabs.lokstep.generated.model.PatchedBuildReleaseNotesUpdateRequest;
import io.loknuslabs.lokstep.generated.model.TrackEnum;
import java.util.List;
import java.util.UUID;

/** Build catalog operations generated from the Builds tag. */
public final class BuildsModule {
  private final BuildsApi api;
  private final String applicationId;

  public BuildsModule(ApiClient client, LokSTEPConfig config) {
    this.api = new BuildsApi(client);
    this.applicationId = config.getApplicationId();
  }

  public ApiClient raw() {
    return api.getApiClient();
  }

  public PaginatedBuildList list(String app, String organization, Integer page)
      throws ApiException {
    return api.v1BuildsList(app, organization, page, null);
  }

  /**
   * Replaces the release notes of every platform build of one version and component. Pass a {@code
   * track} to touch a single track, or {@code null} for all. {@code app} defaults to the configured
   * application. Org owners and admins only.
   */
  public List<Build> updateReleaseNotes(
      String app,
      String versionNumber,
      ComponentEnum component,
      String releaseNotes,
      TrackEnum track)
      throws ApiException {
    PatchedBuildReleaseNotesUpdateRequest body =
        new PatchedBuildReleaseNotesUpdateRequest()
            .app(UUID.fromString(app == null ? applicationId : app))
            .versionNumber(versionNumber)
            .component(component)
            .releaseNotes(releaseNotes);
    if (track != null) {
      body.track(track);
    }
    return api.v1BuildsReleaseNotesPartialUpdate(body);
  }
}
