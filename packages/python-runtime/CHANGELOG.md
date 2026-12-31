# Changelog

## 1.0.10

- No changes. Version bumped after the 1.0.9 release, as the version check requires.

## 1.0.9

- No changes. Version bumped after the 1.0.8 release, as the version check requires.

## 1.0.8

- No changes. Version bumped after the 1.0.7 release, as the version check requires.

## 1.0.7

- No changes. Version bumped after the 1.0.6 release, as the version check requires.

## 1.0.6

- No changes. Version bumped after the 1.0.5 release, as the version check requires.

## 1.0.5

- No changes. Version bumped after the 1.0.4 release, as the version check requires.

## 1.0.4

- No changes. Version bumped after the 1.0.3 release, as the version check requires.

## 1.0.3

- No changes. Version bumped after the 1.0.2 release, as the version check requires.

## 1.0.2

- No changes. Version bumped after the 1.0.1 release, as the version check requires.

## 1.0.1

- No change to the package. The enforced Docker build and promote workflows can record release notes (`ci-v1.1.0`).

## 1.0.0

- First 1.0.0 release. `lokstep-runtime` now shares its version with the TypeScript, Python and Java SDKs. Startup validation is unchanged since 0.2.1.
- `lokstep-runtime register` can register a desktop or mobile artifact: `--artifact-sha256` with one or more `--download-link`, instead of an image. It needs a LokSTEP that accepts artifact builds (loknuslabs/lokstep-services#91).
- New `lokstep-runtime write-build-json`: writes the `build.json` an app carries so it can check for updates.

## 0.2.1

- Pins the first LokSTEP root: `root-staging-2026`, the dev LokSTEP at `https://api.lokstep.net`. Builds signed there now verify and start; 0.2.0 and earlier trust no root and refuse every signed build. The root may only sign manifests that point at that origin. Production LokSTEP has no root yet.

## 0.2.0

- Breaking: Finalize sends a digest, not the file list (LokSTEP 1.2.0 or later). `lokstep-runtime finalize` builds `checksums.json` itself and posts only `{algorithm, checksum_manifest_sha256, file_count, runtime_manifest_sha256}`, a few hundred bytes whatever the size of the image (it was ~4 MB for 30,000 files, over LokSTEP's 2.5 MB request limit). It refuses `hash` output without a `root` and checks that the server signed the digest it sent.
- Breaking: `checksums.json` is schema 2 (same fields as schema 1). `checksums.json.sig` now signs `canonicalize` of the checksum digest statement `{schema_version: 2, type: "checksum_manifest_digest", build_id, algorithm, checksum_manifest_sha256, runtime_manifest_sha256}`, which `load_checksum_manifest` rebuilds from the file and the runtime manifest. Schema 1 files, and envelopes over the file bytes, are refused (`UNSUPPORTED_MANIFEST_VERSION` / `CHECKSUM_SIGNATURE_INVALID`). The statement is a shared canonical vector with lokstep-services.
- New: `checksum_digest_statement(...)`, `RUNTIME_MANIFEST_SCHEMA_VERSION` and `CHECKSUM_MANIFEST_SCHEMA_VERSION` (`SCHEMA_VERSION` stays the runtime manifest's).
- `lokstep-runtime hash` also prints `root` from `lokstep.toml`, so `checksums.json` names the root the startup check verifies.

## 0.1.1

- No package changes. Version bumped so the version check passes after the 0.1.0 release; the reusable build workflows can now run with a CI key (no OIDC).

## 0.1.0

- Published to PyPI (`pip install loknuslabs-lokstep-runtime`) as well as GitHub Packages.
- New package `loknuslabs-lokstep-runtime` (import `lokstep_runtime`). Dependencies: `cryptography` and `httpx` only; it does not depend on the generated SDK client.
- `ErrorCode` with every runtime error code of the build enforcement design, and `ValidationFailure(code, detail)`.
- Canonical JSON (`canonicalize`) identical to LokSTEP's, checked against the shared vectors in `tests/vectors/canonical.json`.
- Signature envelopes and the root → app key certificate chain (`verify_envelope`), judged at the signed document's `issued_at`, never the local clock.
- Pinned root keyring (`PRODUCTION_KEYRING`, shipped empty so every manifest is refused until the production root is added) and `load_keyring(override_path, allow_override)` for staging/test roots.
- `load_runtime_manifest` and `load_checksum_manifest` for `/app/lokstep/runtime-manifest.json` and `checksums.json`. `api.base_url` must be a bare origin; `ApiConfig.origin` is the verified origin.
- `verify_document` verifies an envelope over `canonicalize(document)` for parsed JSON (license responses). Strict JSON parsing refuses lone UTF-16 surrogates, and verification raises only `ValidationFailure` whatever the input holds.
- Signed license validation (`lokstep_runtime.licensing`): `LicenseClient` posts to the manifest's `api.license_validation_url` and verifies the signed answer, nonce, build, installation and app; `validate_with_grace` falls back to the stored answer within `grace_hours` while LokSTEP is unreachable, with a 5-minute clock-rollback guard. Dev mode (`dev_mode_enabled`, `dev_mode_client`) validates against the built-in production API origin and keyring.
- Installation store (`lokstep_runtime.installation`): the `InstallationStore` protocol, `StoredEnvelope`, and `FileInstallationStore`, which creates the installation ID once and atomically, even when replicas race.
- `origin_of` refuses control characters, matching LokSTEP's `normalize_origin`; the shared origin table runs in `tests/test_origin_parity.py`.
- Startup validation (`lokstep_runtime.startup`): `validate(RuntimeConfig(...)) -> ValidationResult` in the design's order (manifest, code paths, checksum signature, protected files, licensing, update check), `exit_code_for` (0/2/3/4/5), and the process-global `is_validated()`. Integrity always runs when the build ships a checksum manifest; `policy.integrity.required = false` only tolerates a missing one. Dev mode logs a loud warning on every start.
- Code-injection paths outside the protected tree (an existing enabled user site, extra site directories or `sys.path` entries, or the environment, see below) refuse startup with `UNEXPECTED_PROTECTED_FILE`. Run every process with `python -I -B`.
- `Revalidator`: revalidates on a daemon thread at `revalidate_after` (clamped to 60 s-24 h), backs off with jitter while LokSTEP is unreachable, and calls `on_failure` once on a definitive failure or when grace ends (default: log CRITICAL and `SIGTERM` the process).
- The anonymous update check (`lokstep_runtime.updates`): `check_for_update` never raises; startup runs it in the background and logs the result.
- CLI `lokstep-runtime validate [--django] [--no-revalidate]` (checks once) and `python -m lokstep_runtime`.
- The pytest plugin makes `validate()` a no-op inside pytest processes only, and allows the keyring override there.
- New runtime-local error code `INTERNAL_ERROR` (exit 5).
- License answers: an unsigned 4xx that is not LokSTEP's own `LICENSE_INVALID` body (a proxy page, a gateway's JSON, a `validation_error`) now counts as unreachable and starts grace instead of refusing at once.
- `StoredEnvelope.from_json` refuses stored times outside the years 2000-9998 and returns UTC; an out-of-range stored time is `LICENSE_GRACE_EXPIRED`, never an exception. Dev mode validation never uses offline grace.
- Code-path checks use the signed checksum manifest's globs: a `sys.path` entry or `PYTHON*` variable inside an integrity-excluded subtree of the root (`media/`, `runtime/`, ...) is refused. The interpreter's scripts directory is accepted on `sys.path` while it holds nothing importable, so console scripts (`gunicorn`, `celery`, `lokstep-runtime`) pass.
- License answers: only authenticated answers are definitive (a verified signed refusal, or LokSTEP's unsigned `LICENSE_INVALID`). Every other unverifiable response, including HTML or unsigned bodies on 200, other 2xx statuses and bodies that fail verification, counts as unreachable and starts grace.
- `RuntimeConfig.on_failure` sets the revalidator's failure handler. A crash of the revalidation loop now calls it with `INTERNAL_ERROR` and clears `is_validated()`. A startup that ran on the stored answer keeps it in memory for the revalidator.
- `validate` CLI: an empty `LOKSTEP_INSTALLATION_FILE` means the default path; log lines are not duplicated when the root logger has handlers.
- Environment-only code injection is refused (ruling R53), at `validate` and in `guard()`: any `PYTHON*` variable outside `PYTHONDONTWRITEBYTECODE`, `PYTHONUNBUFFERED`, `PYTHONIOENCODING`, `PYTHONUTF8`, `PYTHONFAULTHANDLER` and `PYTHONHASHSEED` (this replaces the `PYTHONPATH`/`PYTHONHOME`/`PYTHONUSERBASE`/`PYTHONSTARTUP` coverage rule, and refuses `PYTHONNOUSERSITE`), any `LD_*`/`DYLD_*` variable, `OPENSSL_CONF`, `OPENSSL_MODULES` and `OPENSSL_ENGINES`; a set `sys.pycache_prefix`; and a `sys.platlibdir` other than `lokstep.toml`'s new `[integrity] platlibdir` (default `lib`), which `lokstep-runtime hash` now checks against the hashing interpreter. `InterpreterPaths` gains `pycache_prefix`, `platlibdir`, `isolated` and `dont_write_bytecode`.
- `guard()` (wsgi/asgi entry points, the gunicorn and Celery hooks) refuses to serve, exit 2, unless the process runs under `python -I -B`. Start servers as `python -I -B -m gunicorn --chdir /app ...` / `python -I -B -m celery ...`.
- CI: the reusable build workflow checks out `github.sha` (no `ref` input) and fails unless `HEAD` is that commit; `lokstep-promote.yml` must run on the tag it promotes. The actions' PyPI install mode (`runtime_version`) is removed.
- Docs: "What this does not protect against" (README and `docs/enforced-builds.md`).
- The environment rule refuses a denylist instead of allowing a list (ruling R55, amending R53): only the `PYTHON*` variables that change which code or bytecode CPython 3.10-3.14 loads, or run code at startup, are refused (`REFUSED_PYTHON_ENV_VARS`: `PYTHONPATH`, `PYTHONHOME`, `PYTHONSTARTUP`, `PYTHONUSERBASE`, `PYTHONPYCACHEPREFIX`, `PYTHONPLATLIBDIR`, `PYTHONEXECUTABLE`, `PYTHONINSPECT`, `PYTHONBREAKPOINT`, `PYTHONCASEOK`, `PYTHON_PRESITE`, `PYTHON_FROZEN_MODULES`, `PYTHONWARNINGS`, `PYTHONOPTIMIZE`). The official `python` images' `PYTHON_VERSION`, `PYTHON_SHA256` and pip-related `PYTHON_*` variables, which made every enforced container exit 2, are accepted, as are `PYTHONSAFEPATH`, `PYTHONNOUSERSITE` and `PYTHONMALLOC`. `ALLOWED_PYTHON_ENV_VARS` is removed (nothing used it). `LD_*`, `DYLD_*`, the OpenSSL variables and the interpreter checks are unchanged.
