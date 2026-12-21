# Changelog

## 0.1.0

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
- Code-injection paths outside the protected tree (an existing enabled user site, extra site directories or `sys.path` entries, `PYTHONPATH`/`PYTHONHOME`/`PYTHONUSERBASE`/`PYTHONSTARTUP` outside the app root) refuse startup with `UNEXPECTED_PROTECTED_FILE`. Run the validator with `python -I` and `PYTHONNOUSERSITE=1`.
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
