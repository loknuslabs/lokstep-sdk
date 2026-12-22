# Publishing builds to LokSTEP from GitHub Actions

Two kinds of reusable workflow live in `.github/workflows/`. Call them from your own repository.

| Workflow | What it does |
| --- | --- |
| `publish-build.yml` | Sends one build (version, links, checksum) to the LokSTEP API. |
| `build-info-javascript.yml`, `build-info-python.yml`, `build-info-java.yml` | Work out those values from a JavaScript/TypeScript, Python, or Java project, so you do not type them in. |

Docker images that LokSTEP signs and the app verifies at startup are built by a different workflow, `lokstep-docker-build.yml` (and `lokstep-promote.yml`); see [enforced-builds.md](enforced-builds.md). Use `publish-build.yml` for everything else.

You can use `publish-build.yml` alone and supply every value yourself. The `build-info-*` workflows are optional helpers whose outputs plug into it.

## What you need

1. **The application ID.** The UUID of your application in LokSTEP.
2. **A LokSTEP API key.** Create a user API key for an account that is an **owner or admin of the application's organization**. The endpoint rejects any other user with HTTP 403. A dedicated service account is a good choice. Keys expire, so rotate the secret before then.
3. **The API base URL.** The root of your LokSTEP API, for example `https://api.lokstep.com`. It has no default, so a typo cannot send a key to the wrong host.

Store the key as a repository (or environment) secret named `LOKSTEP_API_KEY`. Never put it in a workflow file or an input.

## `publish-build.yml`

It sends `POST {api_base_url}{endpoint_path}` with `Authorization: Api-Key <key>` and a JSON body. The default path is `/api/v1/github/builds/`.

```yaml
jobs:
  publish-build:
    uses: loknuslabs/lokstep-sdk/.github/workflows/publish-build.yml@main
    with:
      api_base_url: https://api.lokstep.com
      app_id: 00000000-0000-0000-0000-000000000000
      version_number: "1.2.3"
      release_link: https://github.com/your-org/your-repo/releases/tag/v1.2.3
      platform: docker
      track: stable
    secrets:
      LOKSTEP_API_KEY: ${{ secrets.LOKSTEP_API_KEY }}
```

### Inputs

| Input | Required | Default | Notes |
| --- | --- | --- | --- |
| `api_base_url` | yes | | Must be `https://`. `http://` is accepted only for `localhost` and `127.0.0.1`. |
| `app_id` | yes | | Application UUID. |
| `version_number` | yes | | The server stores at most 10 characters. |
| `release_link` | yes | | Release page URL. |
| `platform` | yes | | `macos_silicon`, `macos_intel`, `windows`, `linux_arch`, `linux_deb`, `web`, `android`, `ios`, or `docker`. |
| `release_notes` | no | empty | |
| `track` | no | `dev` | `stable`, `beta`, or `dev`. Only `stable` builds appear on public pages. |
| `deployment_type` | no | `self_hosted` | `self_hosted`, `local`, or `app_store`. |
| `component` | no | `server` | `server`, `client`, or `other`. |
| `download_links` | no | `[]` | A JSON array of URL strings. |
| `checksum` | no | empty | SHA-256 of the artifact. Omitted from the request when empty. |
| `endpoint_path` | no | `/api/v1/github/builds/` | Change only if your deployment differs. |
| `retries` | no | `0` | Retries for transient failures. Keep it at 0 unless you can tolerate a duplicate build, because a request that timed out may already have succeeded. |
| `dry_run` | no | `false` | Validate the inputs and print the request without sending it. |

### Secret and output

| Name | Description |
| --- | --- |
| `LOKSTEP_API_KEY` (secret, required) | The API key. It is masked in logs and sent to `curl` on stdin, so it never appears in a command line. |
| `build_id` (output) | ID of the created build. Empty on a dry run. |

### What it checks

The workflow stops before sending anything when `api_base_url` is not HTTPS, `app_id` is not a UUID, a required value is empty, `download_links` is not a JSON array of strings, or the key contains characters that a key never has (usually stray whitespace). A non-2xx response fails the job and prints the server's error body, so a rejected version or platform is visible in the log.

## The build-info workflows

Each one checks out your repository, installs the language toolchain, optionally runs your build command, then runs [`scripts/build_info.py`](../scripts/build_info.py) from this repository. The script prints and outputs:

| Output | Source |
| --- | --- |
| `version_number` | `package.json`, `pyproject.toml`, or `pom.xml` (or `gradle.properties`), unless you set `version_override`. A leading `v` is dropped by default. |
| `checksum` | SHA-256 of the artifact when `checksum: true`. Empty otherwise. |
| `release_link` | Your `release_link` input, or `https://github.com/<repo>/releases/tag/<release_tag>`. |
| `download_links` | JSON array with one GitHub release asset URL per artifact, when `release_tag` is set. |
| `release_notes` | The `## <version>` section of `changelog_file`, when set. |

### Inputs shared by all three

| Input | Default | Notes |
| --- | --- | --- |
| `working_directory` | `.` | Project directory, relative to the repository root. |
| `build_command` | empty | Run before collecting the information. Skipped when empty. |
| `artifact_pattern` | per language | Glob, relative to `working_directory`. |
| `checksum` | `false` | The glob must match exactly one file, or the job fails and says which files matched. |
| `version_override` | empty | Use this version instead of reading the project file. |
| `strip_v_prefix` | `true` | |
| `changelog_file` | empty | Relative to `working_directory`. |
| `release_tag` | empty | Tag of the GitHub release that hosts the artifact. |
| `release_link` | empty | Overrides the derived release page. |
| `sdk_ref` | `main` | Ref of this repository that supplies `build_info.py`. Pin a tag or commit. |

### Per language

| Workflow | Toolchain input | Default artifact | Version source |
| --- | --- | --- | --- |
| `build-info-javascript.yml` | `node_version` (`20`) | `*.tgz` (from `npm pack`) | `package.json` `version` |
| `build-info-python.yml` | `python_version` (`3.12`) | `dist/*.whl` | `pyproject.toml` `[project] version` |
| `build-info-java.yml` | `java_version` (`17`), `java_distribution` (`temurin`) | `target/*.jar`, ignoring `-sources`, `-javadoc`, and `-tests` jars | `pom.xml` `<version>`, falling back to the parent version, with `${property}` references resolved |

Two cases need `version_override`: a Python project with a dynamic version, and a Maven version that comes from something other than a `<properties>` entry. The job fails and says so rather than guessing.

The derived `download_links` point at assets of the GitHub release `release_tag`. Upload the artifact to that release with the same file name, or your links will 404. The `build-info-*` workflows do not upload anything.

## Examples

### JavaScript: publish when a GitHub release is published

```yaml
name: Publish build to LokSTEP

on:
  release:
    types: [published]

jobs:
  info:
    uses: loknuslabs/lokstep-sdk/.github/workflows/build-info-javascript.yml@main
    with:
      build_command: yarn install --frozen-lockfile && yarn build && npm pack
      checksum: true
      changelog_file: CHANGELOG.md
      release_tag: ${{ github.event.release.tag_name }}

  publish:
    needs: info
    uses: loknuslabs/lokstep-sdk/.github/workflows/publish-build.yml@main
    with:
      api_base_url: https://api.lokstep.com
      app_id: ${{ vars.LOKSTEP_APP_ID }}
      platform: web
      component: client
      track: stable
      version_number: ${{ needs.info.outputs.version_number }}
      release_link: ${{ needs.info.outputs.release_link }}
      download_links: ${{ needs.info.outputs.download_links }}
      checksum: ${{ needs.info.outputs.checksum }}
      release_notes: ${{ needs.info.outputs.release_notes }}
    secrets:
      LOKSTEP_API_KEY: ${{ secrets.LOKSTEP_API_KEY }}
```

### Python

```yaml
jobs:
  info:
    uses: loknuslabs/lokstep-sdk/.github/workflows/build-info-python.yml@main
    with:
      build_command: python -m pip install build && python -m build
      artifact_pattern: dist/*.whl
      checksum: true
      release_tag: ${{ github.event.release.tag_name }}
  publish:
    needs: info
    uses: loknuslabs/lokstep-sdk/.github/workflows/publish-build.yml@main
    with:
      api_base_url: https://api.lokstep.com
      app_id: ${{ vars.LOKSTEP_APP_ID }}
      platform: linux_deb
      component: other
      version_number: ${{ needs.info.outputs.version_number }}
      release_link: ${{ needs.info.outputs.release_link }}
      download_links: ${{ needs.info.outputs.download_links }}
      checksum: ${{ needs.info.outputs.checksum }}
    secrets:
      LOKSTEP_API_KEY: ${{ secrets.LOKSTEP_API_KEY }}
```

### Java

```yaml
jobs:
  info:
    uses: loknuslabs/lokstep-sdk/.github/workflows/build-info-java.yml@main
    with:
      build_command: mvn -B -DskipTests package
      artifact_pattern: target/my-app-*.jar
      checksum: true
      release_tag: ${{ github.event.release.tag_name }}
  publish:
    needs: info
    uses: loknuslabs/lokstep-sdk/.github/workflows/publish-build.yml@main
    with:
      api_base_url: https://api.lokstep.com
      app_id: ${{ vars.LOKSTEP_APP_ID }}
      platform: docker
      version_number: ${{ needs.info.outputs.version_number }}
      release_link: ${{ needs.info.outputs.release_link }}
      download_links: ${{ needs.info.outputs.download_links }}
      checksum: ${{ needs.info.outputs.checksum }}
    secrets:
      LOKSTEP_API_KEY: ${{ secrets.LOKSTEP_API_KEY }}
```

### Without the helpers

```yaml
jobs:
  publish:
    uses: loknuslabs/lokstep-sdk/.github/workflows/publish-build.yml@main
    with:
      api_base_url: https://api.lokstep.com
      app_id: 00000000-0000-0000-0000-000000000000
      version_number: ${{ github.ref_name }}
      release_link: ${{ github.server_url }}/${{ github.repository }}/releases/tag/${{ github.ref_name }}
      platform: docker
      track: dev
    secrets:
      LOKSTEP_API_KEY: ${{ secrets.LOKSTEP_API_KEY }}
```

One build is one platform and one component. To publish several platforms, call `publish-build.yml` once per platform, with a `strategy.matrix` on the calling job.

Try a new setup with `dry_run: true` first.

## Security notes

- Pin `@main` to a tag or commit SHA once you depend on these workflows, and pin `sdk_ref` the same way. A moving ref lets a change here run in your pipeline.
- `publish-build.yml` requests no `GITHUB_TOKEN` permissions. The build-info workflows request `contents: read`.
- Pass the secret with `secrets:` as shown. Do not use `secrets: inherit` in a repository that has secrets this job does not need.
- Pull requests from forks do not receive repository secrets. Publish from `release`, `push` to a protected branch, or `workflow_dispatch`, not from `pull_request`.
- Reusable workflows in a private repository are callable only from repositories that the owner has granted access. The build-info workflows also check out this repository to fetch `scripts/build_info.py`, so they need it to be readable by the calling repository.

## Troubleshooting

| Symptom | Cause |
| --- | --- |
| `LokSTEP rejected the API key (HTTP 401/403)` | The key is wrong or expired, or its user is not an owner or admin of the application's organization. |
| `HTTP 400` with `version_number` | The version is empty or longer than 10 characters. |
| `HTTP 400` with `platform`, `track`, or `component` | The value is not one of the choices above. |
| `Could not reach ...` | Wrong `api_base_url`, or the API is not reachable from GitHub-hosted runners. |
| `checksum needs exactly one file` | `artifact_pattern` matches none or several files. Narrow the glob. |
| `computes its version dynamically` | Set `version_override`. |
