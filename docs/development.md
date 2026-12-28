# SDK development

## Requirements

- Node.js 22.18+ or 24.11+ and Yarn 1. CI uses 24. The published SDK itself still supports Node.js 20
- Python 3.11 or newer (`py` on Windows)
- JDK 17 or newer (`JAVA_HOME` set). The Maven Wrapper under `packages/java` downloads Maven.

No global OpenAPI Generator, `openapi-python-client`, or `openapi-typescript` install is required.

## Handwritten code

Add behavior in the handwritten trees:

- `packages/javascript/src` except `src/generated`
- `packages/python/src/lokstep` except `generated`
- `packages/java/lokstep`
- `packages/portal`

Module methods must call the generated client. Do not re-declare request or response models.

## Checks

TypeScript, from `packages/javascript`:

```bash
yarn install
yarn typecheck
yarn lint
yarn test
yarn build
```

Customer portal, from `packages/portal`. It uses the TypeScript SDK from npm, not the one in this repository, so release an SDK change before the portal needs it.

```bash
yarn install
yarn typecheck
yarn lint
yarn test
yarn build
yarn example
```

`yarn example` starts a small site that mounts the portal. See [its README](../packages/portal/README.md#the-example-site).

Python, from `packages/python` after generation. The generated client uses `httpx2`, which is the HTTP library pinned by `openapi-python-client` 0.30.

```bash
py -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"
.venv\Scripts\ruff check src/lokstep tests
.venv\Scripts\ruff format --check src/lokstep tests
.venv\Scripts\pytest
.venv\Scripts\python -m pip install build
.venv\Scripts\python -m build
```

On Unix the venv binaries live in `.venv/bin`.

Python runtime (`lokstep-runtime`), from `packages/python-runtime`. It is hand-written, depends only on `cryptography` and `httpx`, and must not import the generated SDK client.

```bash
py -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"
.venv\Scripts\ruff check src tests
.venv\Scripts\ruff format --check src tests
.venv\Scripts\pytest
```

`packages/python-runtime/tests/vectors/canonical.json` is a byte-for-byte copy of `lokstep-services/tests/enforcement/vectors/canonical.json`. Change both together. The **Runtime canonical vectors match lokstep-services** CI job checks out the private `loknuslabs/lokstep-services` repository and runs `cmp` on the two files. It needs:

- the `LOKSTEP_SERVICES_READ_TOKEN` repository secret: a fine-grained token with read-only **Contents** access to `loknuslabs/lokstep-services`. Without it (for example on fork pull requests), the job skips the comparison with a notice.
- optionally, the `LOKSTEP_SERVICES_REF` repository variable to compare against a branch, tag or SHA other than `main`.

Java, from `packages/java`:

```bash
./mvnw -B test
./mvnw -B -pl lokstep spotless:check
```

Tests use mocked HTTP. They must not call the production LokSTEP API.

From the repository root, check that each SDK version is semantic, recorded in its changelog, aligned across the Java modules, and not already tagged:

```bash
py scripts/check_versions.py --require-untagged
```

## Configuration shared by every SDK

| Option | Default | Notes |
| --- | --- | --- |
| Base URL | `https://api.lokstep.net` | Absolute `http` or `https` URL. |
| Application ID | required | Sent as the public `app` query when a discover call does not override it. |
| API key | optional | Sent as `Authorization: Api-Key ...` and preferred over a bearer token. |
| Access token | optional | Sent as `Authorization: Bearer ...`. |
| Timeout | `10000` | Milliseconds. |
| Retries | `2` | `0` disables retries. Only `GET` and `HEAD` are retried. |
| Cache | off | Caches `GET` responses that include `Cache-Control: max-age`. |
| Debug | off | Logs method, path, duration, status, and attempt. Credentials are redacted. |

Public calls do not send credentials. Runtime license validation (`POST /api/v1/runtime/license/validate/`) and version checks (`POST /api/v1/runtime/versions/check/`) belong to the separate `lokstep-runtime` package, which verifies the signed envelope; the SDKs only expose the generated typed operations on the raw client. Authenticated module calls fail before the request when neither an API key nor an access token is set.

## Versioning

Each package is versioned independently, starting at `0.1.0`. Record the schema version in `openapi/VERSION` when the committed document changes. Breaking changes to handwritten methods require a major version and a changelog note. Regenerating models after a compatible schema update does not.
