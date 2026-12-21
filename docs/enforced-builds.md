# Enforced Docker builds

`lokstep-docker-build.yml` builds, seals and registers a Docker image whose integrity (and licensing, when the policy requires it) the app enforces at startup through `lokstep-runtime`. LokSTEP resolves the app's policy per channel, signs a runtime manifest and a checksum manifest, and CI seals them into the image under `/app/lokstep/`. Use `publish-build.yml` ([build-publishing.md](build-publishing.md)) for builds that are not enforced Docker images.

## Usage

```yaml
name: release
on:
  push:
    tags: ["v*"]

permissions:
  id-token: write
  contents: read
  packages: write

jobs:
  build:
    uses: loknuslabs/lokstep-sdk/.github/workflows/lokstep-docker-build.yml@ci-v1
    with:
      api_url: https://api.lokstep.com
      app_id: 00000000-0000-0000-0000-000000000000
      version: "1.2.3"
      channel: stable          # dev | beta | stable
      component: server
      image: my-org/my-app     # lower case, no registry
      # platforms: '["linux/amd64","linux/arm64"]'   # default
      # verify: true           # see "Verification" below
    secrets:
      registry_password: ${{ secrets.GITHUB_TOKEN }}   # optional; defaults to GITHUB_TOKEN for ghcr.io
      # lokstep_ci_key: ${{ secrets.LOKSTEP_CI_KEY }}  # optional fallback, see "CI key"
```

Inputs: `api_url`, `app_id`, `version`, `channel`, `component`, `image` (required); `audience`, `registry` (`ghcr.io`), `registry_username` (the actor), `context` (`.`), `dockerfile` (`Dockerfile`), `target` (`app`), `platforms`, `ref`, `release_link`, `promoted_from`, `runtime_version`, `verify`. Outputs: `build_ids` (JSON map of architecture to build ID) and `image_index_digest`.

For each platform one job runs: prepare, build the base image (`--target app`), hash the installed tree inside that image, finalize, seal, verify, push by digest. A final job creates the multi-arch index tagged `<registry>/<image>:<version>`, then one job per architecture registers that architecture's digest together with the index digest. Every call to LokSTEP mints a fresh OIDC token. If any job fails or is cancelled, every prepared build that was not registered is abandoned (best effort; a failed abandon only warns).

Pin the workflow by tag (`@ci-v1`). Inside it, the composite actions are pinned to the same tag; when testing from a branch, change those references in the workflow file in the same commit.

## What your Dockerfile must provide

The workflow needs a named build target (default `app`) that is the finished application image:

- `lokstep-runtime` installed as a dependency of the app (the workflow never installs anything into your image).
- Precompiled bytecode, so no `.pyc` is written at run time: run `python -m compileall` (or `pip install --compile`) during the build, and set `ENV PYTHONDONTWRITEBYTECODE=1`.
- `ENV PYTHONNOUSERSITE=1`.
- `WORKDIR /app`, with `lokstep.toml` at `/app/lokstep.toml` (it names the protected tree).
- The manifests go to `/app/lokstep/`, which the seal layer adds; the seal copies only the four manifest files and never touches protected files.

The workflow runs `docker run --rm --network none --entrypoint python <image> -I -m lokstep_runtime hash ...` to hash the real installed tree, so use a base image that has `python` on its `PATH`.

## Verification

`verify` defaults to `false` for now: the production keyring is empty until the LokSTEP root keys are configured in `lokstep-runtime`, so manifest verification and the sealed-image smoke test (`docker run --network none ... lokstep_runtime verify --offline-integrity`) would fail. While it is `false` the workflow prints a notice and skips both. Set it to `true` as soon as the keyring is configured.

## Trusting your repository in LokSTEP (OIDC)

The workflow authenticates with GitHub's OIDC token; no long-lived secret is needed. In LokSTEP, for the app, add a CI trust entry listing:

- the repository (`owner/name`);
- allowed refs (for example `refs/tags/v*`, `refs/heads/main`);
- allowed workflow files (the caller's `job_workflow_ref`, which includes this reusable workflow);
- allowed channels (`dev`, `beta`, `stable`).

The token's `aud` must equal the backend's `GITHUB_OIDC_AUDIENCE`. By default the workflow requests the audience equal to `api_url`; if your backend uses another value pass it as `audience`. The caller job needs `permissions: id-token: write`.

## CI key (fallback)

Where OIDC is unavailable, pass a LokSTEP CI key (`lkci_...`) as the secret `lokstep_ci_key`. It is used only when no OIDC token can be requested; if both exist, OIDC wins. Keep it as an environment-scoped secret and rotate it.

## Promotion

`lokstep-promote.yml` rebuilds a git tag for a new channel and records the source build (`promoted_from`, the build ID being promoted). Run it by hand (`workflow_dispatch`) or call it from your own workflow; LokSTEP never triggers it.

```yaml
jobs:
  promote:
    uses: loknuslabs/lokstep-sdk/.github/workflows/lokstep-promote.yml@ci-v1
    with:
      tag: v1.2.3
      channel: stable
      promoted_from: 11111111-1111-1111-1111-111111111111
      api_url: https://api.lokstep.com
      app_id: 00000000-0000-0000-0000-000000000000
      component: server
      image: my-org/my-app
```

It checks out the tag (and fails if it does not exist), uses the tag without a leading `v` as the version, and calls `lokstep-docker-build.yml` with `ref: refs/tags/<tag>`. For `workflow_dispatch` the file must exist in your repository; copy it or wrap it.

## Security notes

- Never use `pull_request_target`, and never run these workflows for pull requests from forks: they hold an OIDC token and registry write access.
- Permissions are exactly `id-token: write`, `contents: read`, `packages: write`.
- Third-party actions are pinned by full commit SHA with a version comment; inputs reach shell only through `env:`.
- Secrets are never echoed; `docker login` reads the password from stdin. The LokSTEP actions install `lokstep-runtime` in a step that has no secrets and no OIDC request credentials, then call LokSTEP from a separate step.
- Hashing and verification run with `--network none`.
- No license credential goes into an image; the runtime reads `LOKSTEP_LICENSE_KEY` from the environment only.
- Intermediate per-architecture tags `<image>:lokstep-<build id>-<arch>` are pushed to the registry; the index tag is `<image>:<version>`. Deploy by digest.

## Request size

Finalize sends the file list of the whole protected tree. At about 20,000 files the request body is roughly 2.7 MB. The LokSTEP ingress or proxy in front of the API must allow that: nginx defaults to 1 MB (`client_max_body_size`), so raise it (for example to 8m) for the CI endpoints.

## Hand-off: first run and the `ci-v1` tag (done by a person)

1. In a scratch repository add a minimal app Dockerfile shaped as above and a caller workflow like the usage example, with `api_url` pointing at staging LokSTEP and the OIDC trust entry for that repository in place.
2. Success run: expect two Builds (amd64, arm64) with status `registered` whose digests match the pushed images.
3. Failure runs: with `api_url` pointing at a dead host the job must fail at prepare and push no image; with a forced failure in the push step both builds must end `abandoned`.
4. After a good run, create and push the tag `ci-v1` on the commit that holds the workflows and actions. Move it (never reuse it for incompatible changes) for compatible fixes; use `ci-v2` for breaking ones.
