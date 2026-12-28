# LokSTEP SDKs

Official Java, Python, and TypeScript/JavaScript SDKs for the LokSTEP API.

The backend OpenAPI document is the only source of endpoint, model, and enum definitions. A copy is committed at [openapi/openapi.json](openapi/openapi.json) so applications can install an SDK without generating code or calling the API schema endpoint. Handwritten packages in `packages/` add configuration, authentication, retries, logging, and module access on top of the generated clients.

| SDK | Package | Registry |
| --- | --- | --- |
| TypeScript / JavaScript | `@loknuslabs/lokstep-sdk` | npm |
| Python | `loknuslabs-lokstep-sdk` | PyPI, GitHub Packages |
| Java | `io.loknuslabs:lokstep-sdk-java` | GitHub Packages |
| Python runtime | `loknuslabs-lokstep-runtime` | PyPI, GitHub Packages |
| Customer portal (React) | `@loknuslabs/lokstep-portal` | npm |

Java 17, Python 3.11, and Node.js 20 are the minimum supported runtimes. The Java SDK does not depend on Spring. The Python SDK does not depend on Django. The TypeScript SDK does not depend on React.

```ts
const lokstep = new LokSTEP({
  baseUrl: "https://api.lokstep.net",
  applicationId: "your-application-id",
  apiKey: "your-api-key",
  timeout: 10000,
});

const testimonials = await lokstep.public.testimonials.list();
```

Python and Java expose the same options and the same modules: `public`, `registration`, `licensing`, `builds`, `payments`, `beta`, `feedback`, `analytics`, `audit`, and `appMembers` (`app_members` in Python, `appMembers()` in Java). Java uses `publicApi()` because `public` is a keyword. Application admins read `audit.forApp()`; organization owners and admins read `audit.forOrganization()`; staff read `audit.platform()`. Granting an application role by email with `appMembers.grant` always returns the same acknowledgement, whether the address already has a verified account or receives an invitation.

### Customer portal

The TypeScript SDK can sign customers in to your app's own site through LokSTEP's shared sign-in page: see [packages/javascript](packages/javascript/README.md#customer-portal). It works in the browser, so Python and Java only have the generated operations.

On a React site with MUI, [packages/portal](packages/portal/README.md) has the pages ready-made, in your site's own theme.

### Registration gating

Application administrators choose whether an application is `private` (registration closed), `beta` (invitation required) or `public` (open) from LokSTEP, so opening registration needs no pull request in your code. Use the `registration` module (`registration()` in Java) to read the status with `status` and to register users with `register`, which is sent anonymously for your `applicationId`. A private application raises `RegistrationClosedError` (`RegistrationClosedException` in Java). The gate only protects registration flows that declare the application; keep checking access in your own app for hard enforcement.

### Runtime enforcement

`lokstep-runtime` ([packages/python-runtime](packages/python-runtime/README.md)) is a separate, hand-written Python package for applications whose builds LokSTEP signs. It verifies the signed manifests that CI seals into the image under `/app/lokstep/` against pinned LokSTEP root keys, then checks protected files and licensing as the build's policy requires. It depends only on `cryptography` and `httpx`, not on the generated SDK. Its releases are tagged `runtime-vX.Y.Z`.

## Generate

From this directory, with Python 3.11+ on `PATH` (Windows: `py`):

```bash
./scripts/generate-all.sh
./scripts/generate-typescript.sh
./scripts/generate-python.sh
./scripts/generate-java.sh
./scripts/validate-openapi.sh
./scripts/check-generated.sh
```

PowerShell:

```powershell
py scripts/generate_all.py --sdk all
py scripts/generate_all.py --sdk typescript
py scripts/generate_all.py --sync-from ..\lokstep-service\documentation\openapi.json
py scripts/generate_all.py --source remote --schema-url https://api.lokstep.net/api/schema/
py scripts/generate_all.py --check
```

Generator versions are pinned in [config/tool-versions.json](config/tool-versions.json). The scripts install those tools into the repository. Generation does not publish packages.

See [docs/generation.md](docs/generation.md), [docs/development.md](docs/development.md), and [docs/release.md](docs/release.md).

## Publish builds from CI

Reusable GitHub Actions workflows register your application's builds with LokSTEP and work out the version, checksum, and links for JavaScript, Python, and Java projects. See [docs/build-publishing.md](docs/build-publishing.md).

Enforced Docker builds (signed manifests sealed into the image, multi-arch, with promotion) use `lokstep-docker-build.yml` and `lokstep-promote.yml`; see [docs/enforced-builds.md](docs/enforced-builds.md).
