# lokstep-runtime

`loknuslabs-lokstep-runtime` (import `lokstep_runtime`) enforces LokSTEP build policy inside a running
application. CI seals signed manifests into the image under `/app/lokstep/`; at startup the runtime verifies
them against pinned LokSTEP root keys, checks the protected files, and validates the license when the build's
policy requires one.

Requires Python 3.11+. Dependencies: `cryptography` and `httpx` only. It does not depend on
`loknuslabs-lokstep-sdk`.

## Status

`0.1.0` ships the manifest layer:

- `lokstep_runtime.manifest.canonicalize`: RFC 8785 (JCS) canonical JSON, byte-identical to LokSTEP's.
- `lokstep_runtime.manifest.verify_envelope`: the root → app key certificate chain and Ed25519 signatures.
  Certificates are judged at the document's `issued_at`, never the local clock.
- `lokstep_runtime.manifest.load_runtime_manifest` and `load_checksum_manifest`: load and verify
  `runtime-manifest.json`, `checksums.json` and their `.sig` envelopes.
- `lokstep_runtime.ErrorCode` and `ValidationFailure`.

Integrity verification, licensing, the startup orchestrator, the Django integration, the CLI subcommands
and the pytest plugin's bypass follow in later releases.

```python
from pathlib import Path

from lokstep_runtime import ValidationFailure
from lokstep_runtime.manifest import load_keyring, load_runtime_manifest

try:
    manifest = load_runtime_manifest(
        Path("/app/lokstep"), load_keyring(None, allow_override=False), "<app_id from lokstep.toml>"
    )
except ValidationFailure as failure:
    raise SystemExit(failure.exit_code) from None
```

## Building images

Integrity covers every file under the app root and, by default, the whole interpreter library
directories (`purelib`, and `platlib` when it differs), **including bytecode**. A `.pyc` that is
not in the signed manifest fails startup with `UNEXPECTED_PROTECTED_FILE`, and a `.pyc` outside
`__pycache__` (sourceless bytecode) is always refused. So images must precompile, and must not
write bytecode at runtime:

```dockerfile
RUN python -m compileall -q /app "$(python -c 'import sysconfig;print(sysconfig.get_paths()["purelib"])')" \
                               "$(python -c 'import sysconfig;print(sysconfig.get_paths()["platlib"])')"
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
```

Run `compileall` before `lokstep-runtime hash`; `hash` fails if `lokstep_runtime` is not installed
in the interpreter's `site-packages`, or if it finds sourceless `.pyc` files.

## Root keys

The production keyring ships **empty**, so this release refuses every manifest with
`KEY_CERTIFICATE_INVALID` (fail closed) until a release adds the production root. To add it, edit
`PRODUCTION_ROOTS` in `src/lokstep_runtime/manifest/keyring.py` with the root's kid, the standard base64 of
its raw 32-byte public key, `environment="production"` and its API origin(s), then release a new
`runtime-vX.Y.Z`. The module docstring has the exact entry.

Staging and test roots are trusted only through an override file passed to
`load_keyring(path, allow_override=True)`. Callers allow the override only in dev mode or under the pytest
plugin, and the runtime logs a loud warning when it is used:

```json
{"roots": [{"kid": "staging-root-1", "public_key": "<base64>", "environment": "staging",
            "api_origins": ["https://staging-api.example"]}]}
```

Each root is bound to its `api_origins`: a manifest whose `api.base_url` origin is not one of its root's
origins is refused with `MANIFEST_SIGNATURE_INVALID`. `api.base_url` must be a bare origin (an empty path or `/`,
no query, fragment or user info), so LokSTEP's `ENFORCEMENT_RUNTIME_API_BASE_URL` must be one too. Request URLs
are built from the verified `ApiConfig.origin` plus the fixed paths (`ApiConfig.license_validation_url`,
`ApiConfig.version_check_url`).

## Development

```bash
python3.11 -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/ruff check src tests
.venv/bin/ruff format --check src tests
.venv/bin/pytest
```

`tests/vectors/canonical.json` must stay byte-identical to `lokstep-services/tests/enforcement/vectors/canonical.json`.
CI compares the two (see `docs/development.md` in the repository root). `tests/helpers.py` builds signed
manifests the way LokSTEP does, with throwaway keys.
