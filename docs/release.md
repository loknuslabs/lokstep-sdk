# Releasing an SDK

Generation and publishing are separate. `generate-sdk.yml` never publishes. `publish-sdk.yml` publishes one package, or all of them, when someone runs it manually. The packages are the TypeScript, Python and Java SDKs and the hand-written Python runtime, `lokstep-runtime` (`packages/python-runtime`), and the hand-written React customer portal (`packages/portal`).

## Before a release

1. Regenerate from the schema you intend to ship: `py scripts/generate_all.py --sdk <sdk>`.
2. Run that package's tests, formatter, and build.
3. Bump only that package's version: `packages/javascript/package.json` (and `src/version.ts`), `packages/portal/package.json`, `packages/python/pyproject.toml`, `packages/python-runtime/pyproject.toml` (and `__version__` in `src/lokstep_runtime/__init__.py`), or the `<version>` in `packages/java/pom.xml`, `packages/java/lokstep/pom.xml`, and `packages/java/lokstep-api/pom.xml`. The Java versions must all match.
4. Add a `## X.Y.Z` heading to that package's changelog.
5. Confirm the version with `py scripts/check_versions.py`.

A generated-client diff is not automatically a major release. Bump the major version when a handwritten method, module, or configuration field breaks existing callers.

## Tags

Each SDK has its own tag:

| SDK | Tag |
| --- | --- |
| TypeScript | `js-vX.Y.Z` |
| Python | `python-vX.Y.Z` |
| Java | `java-vX.Y.Z` |
| Python runtime | `runtime-vX.Y.Z` |
| Customer portal | `portal-vX.Y.Z` |

CI checks the version strings and changelog headings on every pull request and push to `main`. That same job fails when `js-vX.Y.Z`, `python-vX.Y.Z`, `java-vX.Y.Z`, `runtime-vX.Y.Z`, or `portal-vX.Y.Z` already exists for the version in the package. A tag push checks that the tag matches the package version. The publish workflow uses the same untagged-version check, then creates the tag and GitHub Release only after the package is published.

## Where packages go

The workflow uses `GITHUB_TOKEN` for GitHub Packages. The token needs `contents: write` and `packages: write`, which the workflow requests. The Python SDK and the Python runtime also go to PyPI with `twine`, using the repository secrets `PYPI_USERNAME` and `PYPI_PASSWORD` as `TWINE_USERNAME` and `TWINE_PASSWORD`: the same secrets django-lokdown and django-lokconfig use.

| SDK | Destination |
| --- | --- |
| TypeScript | npm, `@loknuslabs/lokstep-sdk` |
| Customer portal | npm, `@loknuslabs/lokstep-portal` |
| Java | GitHub Packages Maven, `https://maven.pkg.github.com/loknuslabs/lokstep-sdk` |
| Python | PyPI, `loknuslabs-lokstep-sdk`; GitHub Packages, `ghcr.io/loknuslabs/lokstep-sdk/loknuslabs-lokstep-sdk` |
| Python runtime | PyPI, `loknuslabs-lokstep-runtime`; GitHub Packages, `ghcr.io/loknuslabs/lokstep-sdk/loknuslabs-lokstep-runtime` |

The TypeScript SDK and the customer portal go to npm with [trusted publishing](https://docs.npmjs.com/trusted-publishers), so there is no npm token to store or renew. Each package's settings on npmjs.com name this repository and `publish-sdk.yml` as the trusted publisher, with `npm publish` allowed. Renaming the workflow file breaks publishing until that setting is changed too. Versions of the SDK up to 1.0.0 are also on GitHub Packages.

A package has those settings only once it is on npm, so a new package needs a first version published by hand. Do that once, under a lower number than the one to release, such as `0.0.1`, without committing or tagging it. Then add the trusted publisher and run **Publish SDK** for the real version within 2 days: npm drops a new trusted publisher that hasn't published anything by then.

GitHub Packages has no PyPI index, so the Python and runtime jobs also push the wheel and sdist as one package artifact on `ghcr.io`. The build runs `twine check --strict` before either upload. PyPI never accepts a re-upload of a version, so a rerun skips files PyPI already has. The git tags are still `python-vX.Y.Z` and `runtime-vX.Y.Z`.

The runtime trusts only the LokSTEP roots in `PRODUCTION_ROOTS` in `packages/python-runtime/src/lokstep_runtime/manifest/keyring.py`. From 0.2.1 that is the dev LokSTEP's root; 0.2.0 and earlier shipped with none and refuse every manifest. Before releasing a version that adds a root, check it against a manifest that instance really signed: PyPI releases are permanent and a version number cannot be reused. See [packages/python-runtime/README.md](../packages/python-runtime/README.md).

## What the workflow does

Run **Publish SDK** and choose `typescript`, `python`, `java`, `runtime`, `portal`, or `all`. It runs three stages:

1. **Check versions.** Every selected SDK must have a semantic version, a changelog heading, and no existing release tag. One failure stops the run before anything is built.
2. **Verify.** Each selected SDK is format-checked, tested, and built in its own job. Nothing is published until every one of them passes.
3. **Publish.** Each SDK builds again, publishes, and then gets its git tag and GitHub Release, all in its own job.

With `all`, the publishes run in parallel and are independent: the registries differ, so one failing publish does not cancel the others. If one fails, the others are already out. Fix the problem and run the workflow again with only the failed SDK selected. The SDKs that succeeded are tagged, so selecting `all` again would be refused at the first stage.

Only one run of the workflow executes at a time.

Do not point the generation workflow at the publish workflow.
