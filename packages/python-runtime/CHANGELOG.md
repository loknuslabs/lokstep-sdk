# Changelog

## 0.1.0

- New package `loknuslabs-lokstep-runtime` (import `lokstep_runtime`). Dependencies: `cryptography` and `httpx` only; it does not depend on the generated SDK client.
- `ErrorCode` with every runtime error code of the build enforcement design, and `ValidationFailure(code, detail)`.
- Canonical JSON (`canonicalize`) identical to LokSTEP's, checked against the shared vectors in `tests/vectors/canonical.json`.
- Signature envelopes and the root → app key certificate chain (`verify_envelope`), judged at the signed document's `issued_at`, never the local clock.
- Pinned root keyring (`PRODUCTION_KEYRING`, shipped empty so every manifest is refused until the production root is added) and `load_keyring(override_path, allow_override)` for staging/test roots.
- `load_runtime_manifest` and `load_checksum_manifest` for `/app/lokstep/runtime-manifest.json` and `checksums.json`. `api.base_url` must be a bare origin; `ApiConfig.origin` is the verified origin.
- `verify_document` verifies an envelope over `canonicalize(document)` for parsed JSON (license responses). Strict JSON parsing refuses lone UTF-16 surrogates, and verification raises only `ValidationFailure` whatever the input holds.
