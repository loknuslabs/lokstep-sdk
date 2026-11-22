# Releasing an SDK

Generation and publishing are separate. `generate-sdk.yml` never publishes. `publish-sdk.yml` publishes one SDK when someone runs it manually.

## Before a release

1. Regenerate from the schema you intend to ship: `py scripts/generate_all.py --sdk <sdk>`.
2. Run that package's tests, formatter, and build.
3. Bump only that package's version: `packages/javascript/package.json`, `packages/python/pyproject.toml`, or the `<version>` in `packages/java/pom.xml`, `packages/java/lokstep/pom.xml`, and `packages/java/lokstep-api/pom.xml`. The Java versions must all match.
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

CI checks the version strings and changelog headings on every pull request and push to `main`. That same job fails when `js-vX.Y.Z`, `python-vX.Y.Z`, or `java-vX.Y.Z` already exists for the version in the package. A tag push checks that the tag matches the package version. The publish workflow uses the same untagged-version check, then creates the tag and GitHub Release only after the package is published.

## Where packages go

The workflow uses `GITHUB_TOKEN`. No extra registry secret is required. The token needs `contents: write` and `packages: write`, which the workflow requests.

| SDK | Destination |
| --- | --- |
| TypeScript | GitHub Packages npm, `@loknuslabs/sdk` |
| Java | GitHub Packages Maven, `https://maven.pkg.github.com/loknuslabs/lokstep-sdk` |
| Python | GitHub Packages, `ghcr.io/loknuslabs/lokstep-sdk/lokstep` |

GitHub Packages has no PyPI index. The Python job publishes the wheel and sdist as one package artifact on `ghcr.io`. The git tag is still `python-vX.Y.Z`.

## What the workflow does

1. Check out the repository, including tags.
2. Reject the run when the selected version is already tagged.
3. Format-check, test, and build that SDK.
4. Publish it.
5. Create the git tag and GitHub Release.

Do not point the generation workflow at the publish workflow.
