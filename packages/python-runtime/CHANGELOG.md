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
