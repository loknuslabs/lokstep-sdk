# Enforced Docker builds

`lokstep-docker-build.yml` builds, seals and registers a Docker image whose integrity (and licensing, when the policy requires it) the app enforces at startup through `lokstep-runtime`. LokSTEP resolves the app's policy per channel and signs a runtime manifest; CI hashes the image tree into `checksums.json` and LokSTEP signs its digest. CI seals both into the image under `/app/lokstep/`. Use `publish-build.yml` ([build-publishing.md](build-publishing.md)) for builds that are not enforced Docker images.

## Usage

```yaml
name: release
on:
  push:
    tags: ["v*"]

permissions:
  id-token: write    # OIDC; leave out to authenticate with a CI key instead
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

Inputs: `api_url`, `app_id`, `version`, `channel`, `component`, `image` (required); `audience`, `registry` (`ghcr.io`), `registry_username` (the actor), `actions_ref` (`ci-v1.1.0`), `context` (`.`), `dockerfile` (`Dockerfile`), `target` (`app`), `platforms`, `release_link`, `release_notes` (shown to users by apps, empty by default), `promoted_from`, `verify`. Outputs: `build_ids` (JSON map of architecture to build ID) and `image_index_digest`.

The workflow builds **the commit of the run that called it** (`github.sha`), which is the commit the OIDC token's `sha` claim, the trust's `allowed_refs` check and the signed provenance (`build.source.sha`) describe. It checks that commit out and fails unless `HEAD` equals `github.sha`; there is no `ref` input. To build a tag, run the caller on the tag (a `push: tags` trigger, or "Use workflow from" the tag).

The runtime the actions run is installed from the SDK checkout at the workflow's own commit (see Pinning model), from a hash-locked dependency list. There is no PyPI install mode (`runtime_version` was removed): the runtime is not published to PyPI, and a by-name install would be a dependency-confusion target holding the CI credentials.

For each platform one job runs: prepare, build the base image (`--target app`), hash the installed tree inside that image, finalize, seal, verify, push by digest. A final job creates the multi-arch index (tagged `<image>:lokstep-index-<run id>-<attempt>-<call id>`), then one job per architecture registers that architecture's digest together with the index digest, and only then is the human tag `<image>:<version>-<channel>` added. Every call to LokSTEP mints a fresh OIDC token. If any job fails or is cancelled, every prepared build that was not registered is abandoned (best effort; a failed abandon only warns).

### Pinning model

Callers pin the workflow: `@ci-v1` follows compatible fixes, `@ci-v1.1.0` (an immutable release tag, never moved) or a full commit SHA is stricter. Whatever you pin, the workflow runs **that commit's** own actions, not whatever a moving tag points to later:

1. The `plan` job requests a GitHub OIDC token (audience `lokstep-sdk-ref`, never printed or sent anywhere) and reads its `job_workflow_sha` claim, which is the commit of the workflow file that is running. No verification is needed because the token comes straight from the runner.
2. Each job that needs the actions checks `loknuslabs/lokstep-sdk` out at that SHA into `.lokstep-sdk/` and uses them by local path (`./.lokstep-sdk/.github/actions/...`). Your own repository is checked out into `src/`, so the SDK is never in your build context; `context` and `dockerfile` are relative to your repository root (no `..`, no leading `/`).
3. Without OIDC (CI key only, no `id-token: write`) it uses the input `actions_ref`, which must be an immutable `ci-vX.Y.Z` tag (checked out as `refs/tags/...`, so a same-named branch can't win) or a full SHA and defaults to `ci-v1.1.0`. Never move a `ci-vX.Y.Z` tag.

Third-party actions are pinned by SHA. A workflow cannot call another at a dynamic ref, so `lokstep-promote.yml` calls `lokstep-docker-build.yml@ci-v1.1.0`; pinning promote to a SHA still builds with the workflow at that tag. A release bump changes that tag, the `actions_ref` default and these docs together (a test checks the two agree). The SDK repository must be readable with the job's token (public or internal).

### Tags and re-runs

- Per architecture: `<image>:lokstep-<build id>-<arch>` (unique; the digest is read from the local image after the push). Builds use `--provenance=false --sbom=false` so each architecture is one manifest. Docker Hub (`docker.io`) is not supported as the registry; use a host such as `ghcr.io`.
- Index: `<image>:lokstep-index-<run id>-<run attempt>-<call id>` (unique, and the tag the digest is read from). The human tag `<image>:<version>-<channel>` is added only after every architecture is registered (a rebuild or promotion re-points it). Before registering, the index is checked to list exactly the per-architecture digests. Deploy by digest.
- One workflow run may call this workflow more than once, for example for a server and a client image. Each call picks a random call ID and uses it in its artifact names and index tag, so calls never touch each other's builds.
- Artifacts used to pass IDs and digests carry the call ID and the run attempt in their name. Use **Re-run all jobs**: "Re-run failed jobs" cannot work, because the first attempt's builds were already abandoned.

## What your Dockerfile must provide

Example:

```dockerfile
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt   # includes loknuslabs-lokstep-runtime
COPY . .
RUN python -m compileall -q /app

FROM python:3.12-slim AS app
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY --from=builder /usr/local /usr/local
COPY --from=builder /app /app
COPY lokstep.toml /app/lokstep.toml
# the app calls lokstep_runtime.startup.validate(...) before it binds (see the runtime README)
CMD ["python", "-I", "-B", "main.py"]
```

The workflow needs a named build target (default `app`) that is the finished application image:

- `lokstep-runtime` installed as a dependency of the app (the workflow never installs anything into your image).
- Precompiled bytecode, so no `.pyc` is written at run time: run `python -m compileall` (or `pip install --compile`) during the build, and set `ENV PYTHONDONTWRITEBYTECODE=1`.
- Every Python process started as `python -I -B` (for Django: `python -I -B -m gunicorn --chdir /app ...`, `python -I -B -m celery ...`; see the runtime README). The runtime refuses to start when the environment sets a `PYTHON*` variable that changes which code or bytecode Python loads, or runs code at startup (`PYTHONPATH`, `PYTHONHOME`, `PYTHONSTARTUP`, `PYTHONUSERBASE`, `PYTHONPYCACHEPREFIX`, `PYTHONPLATLIBDIR`, `PYTHONEXECUTABLE`, `PYTHONINSPECT`, `PYTHONBREAKPOINT`, `PYTHONCASEOK`, `PYTHON_PRESITE`, `PYTHON_FROZEN_MODULES`, `PYTHONWARNINGS`, `PYTHONOPTIMIZE`), any `LD_*`/`DYLD_*` variable, or `OPENSSL_CONF`/`OPENSSL_MODULES`/`OPENSSL_ENGINES`. Other `PYTHON*` names are accepted, including the official `python` images' own `PYTHON_VERSION` and `PYTHON_SHA256`; `PYTHONNOUSERSITE` is not needed (`-I` disables the user site). The Django guard also refuses a process not started with `-I -B`.
- `[integrity] platlibdir` in `lokstep.toml` when the image's Python uses `lib64` (`hash` refuses an interpreter whose `sys.platlibdir` differs from it; the default is `lib`).
- `WORKDIR /app`, with `lokstep.toml` at `/app/lokstep.toml` (it names the protected tree).
- The manifests go to `/app/lokstep/`, which the seal layer adds; the seal copies only the four manifest files and never touches protected files.

The workflow runs `docker run --rm --network none --entrypoint python <image> -I -m lokstep_runtime hash ...` to hash the real installed tree, so use a base image that has `python` on its `PATH`.

## Verification

`verify` defaults to `false` for now: the production keyring is empty until the LokSTEP root keys are configured in `lokstep-runtime`, so manifest verification and the sealed-image smoke test (`docker run --network none ... lokstep_runtime verify --offline-integrity`) would fail. While it is `false` the workflow prints a notice and skips both. Set it to `true` as soon as the keyring is configured.

## Trusting your repository in LokSTEP (OIDC)

The workflow authenticates with GitHub's OIDC token; no long-lived secret is needed. In LokSTEP, for the app, add a CI trust entry listing:

- the repository (`owner/name`);
- allowed refs (for example `refs/tags/v*`, `refs/heads/main`);
- allowed workflow files. `job_workflow_ref` is the ref of the *reusable* workflow that is running, not the caller's: `loknuslabs/lokstep-sdk/.github/workflows/lokstep-docker-build.yml@<ref>`. For promotion it is the nested build workflow, never `lokstep-promote.yml`. Allow the build workflow at the refs you use; to also limit which of your workflows may call it, use the token's `workflow_ref` (the caller);
- allowed channels (`dev`, `beta`, `stable`).

The token's `aud` must equal the backend's `GITHUB_OIDC_AUDIENCE`. By default the workflow requests the audience equal to `api_url`; if your backend uses another value pass it as `audience`. The caller job needs `permissions: id-token: write`.

## CI key (fallback)

Where OIDC is unavailable, pass a LokSTEP CI key (`lkci_...`) as the secret `lokstep_ci_key`. It is used only when no OIDC token can be requested; if both exist, OIDC wins. So a caller that authenticates with a key must not grant `id-token: write`: grant only `contents: read` and `packages: write`. The workflows declare no permissions of their own and inherit the caller's. Create the key in LokSTEP (the app's CI keys page) with the scopes `build:prepare`, `build:finalize` and `build:register` and only the channels you build for. Store it as a repository secret (a job that calls a reusable workflow cannot select an environment) and rotate it.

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

**Run it on the tag.** Dispatch it with "Use workflow from: Tags → `<tag>`" (`gh workflow run lokstep-promote.yml --ref v1.2.3 ...`), or call it from a workflow that runs on the tag. It fails unless `github.ref` is `refs/tags/<tag>` and the tag resolves to `github.sha`, because the OIDC token (and so the trust's `allowed_refs`, `source_ref`, `source_sha` and the signed provenance) describes the ref the run was started on. A promotion dispatched from `main` would otherwise build the tag's code under `main`'s provenance and bypass `allowed_refs`. So the trust entry must allow the tag refs (`refs/tags/v*`). It uses the tag without a leading `v` as the version and calls `lokstep-docker-build.yml`, which builds `github.sha` (the tag's commit). For `workflow_dispatch` the file must exist in your repository; copy it or wrap it.

## Registering desktop and mobile builds

Builds that aren't Docker images (Electron apps, Android bundles) can be registered too, so that they can tell their users about updates. They are **not enforced**: LokSTEP freezes `integrity_required` off for them, because a desktop or mobile app has no trusted runtime to check its files. This needs a LokSTEP that accepts these distributions (loknuslabs/lokstep-services#91); an older one refuses `prepare`.

| `distribution` | `platform` |
| --- | --- |
| `electron` | `macos_silicon`, `macos_intel`, `windows`, `linux` |
| `play` | `android` |

The order matters, because the app has to be bundled with its own build ID:

```yaml
- id: prepare
  uses: loknuslabs/lokstep-sdk/.github/actions/prepare@ci-v1
  with:
    api_url: ${{ vars.LOKSTEP_API_URL }}
    app_id: ${{ vars.LOKSTEP_WEB_APP_ID }}
    version: "1.2.0"
    channel: stable
    distribution: electron
    platform: macos_silicon
    architecture: arm64
    component: client
- uses: loknuslabs/lokstep-sdk/.github/actions/build-json@ci-v1
  with:
    api_url: ${{ vars.LOKSTEP_API_URL }}
    manifest_dir: ${{ steps.prepare.outputs.manifest_dir }}
    channel: stable
    version: "1.2.0"
    out: client/public/lokstep/build.json
# Nothing is hashed: finalize takes an empty file list.
- run: echo '{"algorithm":"sha256","root":"/","files":{}}' > files.json
- uses: loknuslabs/lokstep-sdk/.github/actions/finalize@ci-v1
  with:
    api_url: ${{ vars.LOKSTEP_API_URL }}
    app_id: ${{ vars.LOKSTEP_WEB_APP_ID }}
    build_id: ${{ steps.prepare.outputs.build_id }}
    manifest_dir: ${{ steps.prepare.outputs.manifest_dir }}
# ... build, sign and upload the app here, with build.json bundled in ...
- uses: loknuslabs/lokstep-sdk/.github/actions/register@ci-v1
  with:
    api_url: ${{ vars.LOKSTEP_API_URL }}
    build_id: ${{ steps.prepare.outputs.build_id }}
    artifact_sha256: sha256:${{ steps.package.outputs.sha256 }}
    download_links: |
      https://downloads.example.com/app-1.2.0-arm64.dmg
      https://downloads.example.com/app-1.2.0-arm64.zip
    release_link: https://github.com/my-org/my-app/releases/tag/v1.2.0
```

- **`build.json`** is what the app reads at run time: `{"schema": 1, "app_id", "build_id", "api_url", "channel", "version"}`. The IDs come from the manifest `prepare` wrote, and `channel` and `version` must be what `prepare` was given. It holds nothing secret. Pass `build_id` to `versions.check()` in the TypeScript SDK.
- **`register`** takes either an image or an artifact, never both. For an artifact, give the SHA-256 of the main file and 1 to 50 download links. An artifact can be registered once.
- **Runners:** the actions run on Linux and macOS. They don't support Windows runners, so for a Windows app run `prepare`, `build-json`, `finalize` and `register` in Linux jobs, and pass `build.json` and the artifact's hash between the jobs.
- On failure, call the `abandon` action with the build ID, as for images.

## What this does not protect against

An enforced build gives authenticity (LokSTEP signed the policy and the file list), integrity detection (the protected files are the signed ones) and enforceable validation inside a trusted runtime. It does not make the image tamper-proof (design §11, D15). The runtime README's section of the same name has the details:

- **A patched verifier or interpreter** skips every check: they run inside the process they judge.
- **The standard library is not hashed** (nor `lib-dynload`). Only the app root and `site-packages` are; root in the container can change the standard library. The environment-only routes to a different one (`PYTHONPLATLIBDIR`, `PYTHONHOME`) are refused.
- **Files changed after startup validation** run until the next restart: files are verified once, at start.
- **Offline grace trusts the local clock**: with LokSTEP blocked, a frozen or rolled-back clock keeps the grace window open (moving it before the signed `issued_at` is refused; `LD_PRELOAD` is refused).
- **Revocation is online only**: a build that never reaches LokSTEP keeps its last valid answer until grace ends, and builds whose policy needs no license are never asked (D7).
- **`PYTHON*` variables off the denylist** are not refused (a name a later CPython adds, or one missed). This is defence in depth: under `python -I`, which the guard requires, Python ignores every `PYTHON*` variable; a process started without `-I` honours them.
- **Proxy and CA environment variables** (`HTTPS_PROXY`, `SSL_CERT_FILE`, ...) are honoured. Answers are signed, so the worst they do is make LokSTEP unreachable (the offline-grace case).
- **Native code and the base image**: `LD_*`, `DYLD_*` and the OpenSSL module variables are refused and the guard requires `python -I -B`, but a modified base image (`libc`, `libssl`, the `python` binary, `/etc/ld.so.preload`), a container-runtime hook or an attached debugger cannot be detected from inside the process.
- **Import hooks outside the checked paths** (editable installs, other `sys.meta_path` finders) are not inspected.

## Security notes

- Never use `pull_request_target`, and never run these workflows for pull requests from forks: they hold an OIDC token and registry write access.
- The workflows declare no permissions and inherit the caller job's: `contents: read` and `packages: write`, plus `id-token: write` for OIDC. Grant nothing else.
- Third-party actions are pinned by full commit SHA with a version comment; the SDK's own actions run from the SHA of the workflow that is executing (see Pinning model); inputs reach shell only through `env:`. The workflows refuse to run for `pull_request_target` and fork pull requests (checked from the caller's event).
- Secrets are never echoed; `docker login` reads the password from stdin. The LokSTEP actions install `lokstep-runtime` in a step that has no secrets and no OIDC request credentials, then call LokSTEP from a separate step.
- Hashing and verification run with `--network none`.
- No license credential goes into an image; the runtime reads `LOKSTEP_LICENSE_KEY` from the environment only.

## Finalize

Finalize sends a fixed-size request, whatever the size of the image (LokSTEP 1.2.0 and `lokstep-runtime` 0.2.0 or later):

```json
{"algorithm": "sha256", "checksum_manifest_sha256": "<64 hex>", "file_count": 30000,
 "runtime_manifest_sha256": "<64 hex>"}
```

`lokstep-runtime finalize` builds `checksums.json` (schema 2: `build_id`, `algorithm`, `root`, `include`, `exclude`, `files`) from the `hash` output and writes its canonical bytes into the image. LokSTEP never sees the file list: it signs `canonicalize` of the statement `{"schema_version": 2, "type": "checksum_manifest_digest", "build_id", "algorithm": "sha256", "checksum_manifest_sha256", "runtime_manifest_sha256"}` with the build's app key and returns the envelope, which CI writes as `checksums.json.sig`. At startup the runtime rebuilds the statement from the two files it reads, verifies the envelope over it and then checks every protected file against `checksums.json`. `file_count` is used only to refuse an empty tree when integrity is required (at most 200,000).

Earlier versions sent every file's hash to Finalize (about 4 MB for 30,000 files), which LokSTEP's 2.5 MB request limit refused with a bare `HTTP 400`. Images built with runtime 0.1 cannot be verified by 0.2 and must be rebuilt.

## Trial run and release

1. In a scratch repository add a minimal app Dockerfile shaped as above and a caller workflow like the usage example, with `api_url` pointing at staging LokSTEP and the OIDC trust entry for that repository in place.
2. Success run: expect two Builds (amd64, arm64) with status `registered` whose digests match the pushed images.
3. Failure runs: with `api_url` pointing at a dead host the job must fail at prepare and push no image; with a forced failure in the push step both builds must end `abandoned`.
4. After a good run, release: raise the `ci-vX.Y.Z` version in the pull request, in the `actions_ref` defaults of both workflows and in the promote workflow's `uses:` line, and merge. Once every check passes on `main`, CI (`scripts/tag_ci.py`) creates the immutable tag and moves `ci-vX` to it. Everyone on `@ci-v1` gets the change at that moment, so do the runs above before merging. Raise the major version for breaking changes. Without a raised version CI tags nothing, and warns when the workflows or actions changed.
5. Protect the tags: create a repository tag ruleset on `ci-v*.*.*` that blocks update and deletion (or use immutable releases), and a ruleset that blocks creating branches named `ci-v*`.
