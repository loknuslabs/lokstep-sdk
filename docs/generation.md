# Generating the LokSTEP SDKs

All three SDKs are generated from [openapi/openapi.json](../openapi/openapi.json). That file is a copy of the LokSTEP backend schema (`LokStep API`, recorded in [openapi/VERSION](../openapi/VERSION)). Do not hand-edit it and do not hand-edit generated sources.

## Layout

| Path | Owner |
| --- | --- |
| `openapi/openapi.json` | Canonical schema. Replace it only through the generation script. |
| `packages/javascript/src/generated/schema.d.ts` | `openapi-typescript`. Types only. |
| `packages/python/src/lokstep/generated/` | `openapi-python-client --meta none`. |
| `packages/java/lokstep-api/` | OpenAPI Generator `java` / `okhttp-gson`. |
| `packages/*/src` outside `generated`, and `packages/java/lokstep/` | Handwritten SDK. The generator does not write these files. |

## Commands

`scripts/generate_all.py` is the implementation. The `.sh` wrappers call it so the same entry points work in bash.

```bash
./scripts/generate-all.sh
./scripts/generate-typescript.sh
./scripts/generate-python.sh
./scripts/generate-java.sh
./scripts/validate-openapi.sh
./scripts/check-generated.sh
```

Arguments:

| Flag | Meaning |
| --- | --- |
| `--sdk all\|typescript\|python\|java` | Which client to regenerate. |
| `--source repository\|remote` | Read the committed file, or download a schema. |
| `--schema-url` | URL used when `--source remote` is set. Defaults to the URL in `config/tool-versions.json`. |
| `--sync-from` | Copy a local schema, validate it, then replace `openapi/openapi.json`. |
| `--check` | Regenerate into a temporary directory and fail if the committed generated files differ. |
| `--validate-only` | Validate the schema and exit. |

A remote or `--sync-from` schema replaces the committed document only after OpenAPI validation succeeds. `--check` does not publish anything.

drf-spectacular currently emits `default: ""` on a few string fields that also set `minLength: 1`. That combination is invalid OpenAPI. The script removes those empty defaults before validation and generation, and writes the corrected document back when it came from a sync or from the committed file. It does not add endpoints or types.

The schema also contains `NullEnum` with `enum: [null]`. OpenAPI Generator emits a Java enum with no constants, which does not compile. `generate-java` rewrites that one file to a `NULL` constant after generation. The rewrite is part of the pipeline, so `check-generated` applies it too.

## Pinned tools

Versions live in [config/tool-versions.json](../config/tool-versions.json).

- `@redocly/cli` is not required. The script validates with the pinned `openapi-spec-validator` inside `packages/python/.venv`.
- TypeScript generators come from `packages/javascript` devDependencies and Yarn. The script refuses a different `openapi-typescript` version.
- Python generation uses `packages/python/.venv`, not a global `openapi-python-client`. The generator's own post hooks are disabled (`post_hooks: []` in `config/python-client-config.yaml`) because they ran ruff with whichever config sat next to the output, so a temporary `--check` directory produced different files than the package tree. `generate_all.py` instead runs `ruff check --isolated --fix` (imports) and `ruff format --isolated --line-length 100`, which gives the same result in any directory. The package depends on `httpx2`, which is what the generated client imports.
- Java generation downloads `openapi-generator-cli` into `.tools/` and runs `java -jar`. Docker is an equivalent path:

```bash
docker run --rm -v "$PWD":/local openapitools/openapi-generator-cli:v7.27.0 generate \
  -g java \
  -i /local/openapi/openapi.json \
  -o /local/packages/java/lokstep-api \
  -c /local/config/openapi-generator-java.yaml \
  --global-property apiTests=false,modelTests=false,apiDocs=false,modelDocs=false
```

Use the image tag recorded as `openapiGeneratorImage`. JDK 17 or newer is required. Maven itself is provided by `packages/java/mvnw`.

## Schema gaps

The backend currently publishes the schema with `SPECTACULAR_SETTINGS['AUTHENTICATION_CLASSES']` empty, so `components.securitySchemes` is absent. The handwritten SDKs still send `Authorization: Api-Key <key>` or `Authorization: Bearer <jwt>`, which is the contract documented by the service. Public operations are those whose path contains `/api/v1/public/`. The backend should add the real security schemes to OpenAPI so the generators can describe them.

`GET /api/v1/public/apps/{app_id}/registration/` (registration status) is public too, and `POST /api/v1/user/register/` is sent without credentials by the handwritten SDKs so the registration gate sees an anonymous caller. The `registration` module in each SDK wraps both.

`POST /api/v1/portal-sign-in/token/` is public as well: the code or refresh token in the form is the only credential. The other `/api/v1/portal/` operations take a customer's portal token, never an API key. The TypeScript SDK's `portal()` handles both.

The public content operations that exist today are apps, testimonials, blog posts, FAQs, newsletters, and builds. `public.downloads` (newest stable build per component and platform) and `public.changelog` (full stable release history) both call `GET /api/v1/public/builds/`. Pricing, features, and announcements are not in the schema. Those SDK accessors raise an unsupported error instead of inventing types.

## Generator post-processing

`openapi-python-client` has two defects that `scripts/generate_all.py` corrects after generation, so `check-generated` applies them too:

- Operations with a required request body annotate it with `Unset` but only import `UNSET`, so the module raises `NameError` on import. The missing import is added.
- The schema lists JSON, form, and multipart bodies for one model. The generator emits three `isinstance` branches that all match, so a multipart body replaced the JSON one and list fields such as `recipients` were mangled. Only the JSON branch is kept.

## Known schema mismatch

License responses embed the full `app` and `user` objects, while the schema describes `app` as a UUID and `user` as an integer. The generated Python `LicenseKey` model cannot parse a real response until the backend schema describes the embedded objects.

## Review

Generated files are committed. A pull request that changes the schema should also regenerate clients so `./scripts/check-generated.sh` stays green. A generated diff does not by itself require a major SDK release. Major versions are for breaks in the handwritten public surface.

## Weekly update

`.github/workflows/update-from-service.yml` runs every Monday at 14:00 UTC, and it can also be started with `workflow_dispatch`. It checks out `loknuslabs/lokstep-services` and regenerates all three clients from `documentation/openapi.json`. When the schema or generated clients change, the job formats the SDKs, runs their tests, and opens a pull request on `update-sdks-from-service`. It does not publish.

The `lokstep-services` repository has to allow Actions in this repository to read it. A `LOKSTEP_SERVICES_READ_TOKEN` secret is used instead when that token is set.
