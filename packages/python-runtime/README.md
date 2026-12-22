# lokstep-runtime

`loknuslabs-lokstep-runtime` (import `lokstep_runtime`) enforces LokSTEP build policy inside a running
application. CI seals signed manifests into the image under `/app/lokstep/`; at startup the runtime verifies
them against pinned LokSTEP root keys, checks the protected files, and validates the license when the build's
policy requires one.

Requires Python 3.11+. Dependencies: `cryptography` and `httpx` only. It does not depend on
`loknuslabs-lokstep-sdk`.

```bash
pip install "loknuslabs-lokstep-runtime[django]"   # from PyPI; drop [django] outside Django
```

It is also on GitHub Packages as `ghcr.io/loknuslabs/lokstep-sdk/loknuslabs-lokstep-runtime`. In a Docker
build, pin it with `--require-hashes` (see [docs/enforced-builds.md](../../docs/enforced-builds.md)).

## Status

`0.1.0` ships the manifest layer, integrity verification, licensing and startup validation:

- `lokstep_runtime.manifest`: RFC 8785 (JCS) canonical JSON, the root → app key certificate chain, and
  `load_runtime_manifest` / `load_checksum_manifest`. Certificates are judged at the document's `issued_at`,
  never the local clock.
- `lokstep_runtime.integrity`: `lokstep.toml`, tree hashing (CI) and verification.
- `lokstep_runtime.licensing`: signed license validation, the offline grace fallback and the `Revalidator`.
- `lokstep_runtime.startup`: `validate(config) -> ValidationResult`, `exit_code_for`, `is_validated`.
- `lokstep_runtime.updates`: the anonymous update check.
- The `lokstep-runtime` CLI (`hash`, `verify`, `validate`) and the pytest plugin.
- `lokstep_runtime.django` (extra `[django]`): `guard()`, the database installation store,
  `validate --django` and `manage.py lokstep_validate`. The core package never imports Django.

## Startup validation

```python
from lokstep_runtime.installation import FileInstallationStore
from lokstep_runtime.startup import RuntimeConfig, exit_code_for, validate

result = validate(
    RuntimeConfig(store=FileInstallationStore("/app/runtime/lokstep-installation.json"))
)
if not result.ok:
    raise SystemExit(exit_code_for(result))
```

`validate()` never raises. It stops at the first refusal and returns a `ValidationResult(ok, errors, build,
policy, dev_mode, revalidator, ...)`; `exit_code_for(result)` is the process exit code: 0 ok, 2 integrity,
3 licensing, 4 manifest/config, 5 internal (`INTERNAL_ERROR`, a bug in the runtime). The order is:

1. read `lokstep.toml` and decide dev mode;
2. load `runtime-manifest.json`, verify the certificate chain and signature, the `app_id` against
   `lokstep.toml`, and the `schema_version`;
3. refuse code-injection paths outside the protected tree (below);
4. verify the checksum manifest's signature, then every protected file. Integrity always runs when the
   build ships a checksum manifest; `policy.integrity.required = false` only tolerates a missing one;
5. if the policy requires licensing: get the installation ID, validate the license (falling back to the
   stored answer within `grace_hours` while LokSTEP is unreachable), store the answer, start the
   revalidator;
6. if `updates.enabled` and `updates.check_on_startup`: check for an update in the background;
7. mark the process validated (`is_validated()`).

With licensing disabled no request goes to the license API, so a build with updates disabled starts with
no network at all. `RuntimeConfig.store` may be a factory (a zero-argument callable); it is called only
when licensing runs.

The license key comes from `LOKSTEP_LICENSE_KEY` (a Kubernetes Secret), never from the image, and logs and
errors show at most its last 4 characters.

### The `validate` CLI

```bash
python -I -B -m lokstep_runtime validate [--dir /app/lokstep] [--config /app/lokstep.toml] [--django]
```

It checks **once** and exits with `exit_code_for`: it never starts the revalidator, so `--no-revalidate` is
the default (the flag is accepted). Long-running processes get periodic revalidation from `guard()`, which
runs the same validation in-process. Its installation store is `FileInstallationStore` at
`$LOKSTEP_INSTALLATION_FILE` (default `/app/runtime/lokstep-installation.json`, a directory shared by the
replicas); `--django` keeps it in the app database instead (see "Django" below). It waits up to 3 s for the update check to
log its result; that result never changes the exit code. `verify --offline-integrity` still checks the
manifests and protected files only, with no licensing and no network.

### Code outside the protected tree

Outside dev mode, validation refuses to start (`UNEXPECTED_PROTECTED_FILE`, exit 2) before it trusts the
integrity result when Python could import code that integrity does not cover:

- the user site is enabled and the user site directory exists;
- `site.getsitepackages()` lists an existing directory other than the protected `purelib`/`platlib`, or
  `sys.path` holds an existing entry outside the app root, `purelib`, `platlib` and the standard library
  (compared by realpath);
- the environment can load code (rulings R53, R55): a `PYTHON*` variable that changes which code or bytecode
  CPython 3.10-3.14 loads, or runs code at startup, is set (non-empty; Python ignores empty ones). These are
  `PYTHONPATH`, `PYTHONHOME`, `PYTHONSTARTUP`, `PYTHONUSERBASE`, `PYTHONPYCACHEPREFIX` (bytecode read from a
  writable directory), `PYTHONPLATLIBDIR` (a relocated standard library with its own `sitecustomize.py`),
  `PYTHONEXECUTABLE`, `PYTHONINSPECT`, `PYTHONBREAKPOINT`, `PYTHONCASEOK`, `PYTHON_PRESITE`,
  `PYTHON_FROZEN_MODULES`, `PYTHONWARNINGS` (a filter category such as `mod.Cls` imports `mod`) and
  `PYTHONOPTIMIZE` (`lokstep_runtime.startup.REFUSED_PYTHON_ENV_VARS`). Any `LD_*` / `DYLD_*` variable
  (`LD_PRELOAD`: native code, e.g. a faked clock) or `OPENSSL_CONF`, `OPENSSL_MODULES` or `OPENSSL_ENGINES`
  (an OpenSSL provider config) is refused when present at all. Every other `PYTHON*` name is accepted: the
  official `python` images set `PYTHON_VERSION` and `PYTHON_SHA256` (older tags also `PYTHON_PIP_VERSION`,
  `PYTHON_GET_PIP_URL`, ...), and `PYTHONUNBUFFERED`, `PYTHONMALLOC`, `PYTHONSAFEPATH` or `PYTHONNOUSERSITE`
  cannot add code. `python -I` ignores `PYTHON*` itself, but the validator reads `os.environ`, the
  environment the server it hands over to inherits, so it refuses before the server starts;
- the interpreter already reads code from elsewhere: `sys.pycache_prefix` is set, or `sys.platlibdir` is not
  `[integrity] platlibdir` (default `lib`; `lokstep-runtime hash` refuses an image whose interpreter
  differs, so set it to `lib64` on Fedora-style Pythons).

Proxy and CA variables (`HTTPS_PROXY`, `SSL_CERT_FILE`, ...) are not refused; see "What this does not protect
against".

A directory under the app root counts only when the checksum manifest covers it (`media/`, `runtime/` and
other excluded subtrees are refused). The interpreter's scripts directory (where `gunicorn`, `celery` and
`lokstep-runtime` live) is accepted while it holds nothing importable (no `*.py`, `*.pyc`, `*.pyd`, `*.so`,
`*.pth`, no subdirectory), even inside the root under an excluded subtree, e.g. `/app/.venv/bin` with
`.venv/**` excluded.

So start **every** Python process of the image with `python -I -B` (isolated: no working directory or
script directory on `sys.path`, no user site, no `PYTHON*` variables; `-B`: no bytecode written into the
sealed tree, because `-I` also ignores `PYTHONDONTWRITEBYTECODE`). `PYTHONNOUSERSITE` is not needed (`-I`
already disables the user site):

```dockerfile
ENV PYTHONDONTWRITEBYTECODE=1
ENTRYPOINT ["python", "-I", "-B", "-m", "lokstep_runtime", "validate"]
```

The Django guard refuses to serve (exit 2) unless its process runs with `-I -B` (see "Django"). These checks
run inside the interpreter they judge: code that ran before them is out of their reach (see "What this does
not protect against").

Keep a `WORKDIR` that integrity covers (the app root, not `media/` or `runtime/`), since the current
directory can be on `sys.path`. Distribution Pythons whose `site.getsitepackages()` lists extra existing
`dist-packages` directories are refused too; use the official `python` images.

## What this does not protect against

The runtime gives **authenticity** (LokSTEP signed this build's policy and file list), **integrity detection**
(the protected files are the ones that were signed) and **enforceable validation inside a trusted runtime**
(licensing and channel rules run before the app serves). It is not tamper resistance (design §11, D15).
Whoever controls the container or host can get around it. In particular:

- **A patched verifier or interpreter.** Every check runs inside the Python process it judges. Someone who
  can change `lokstep_runtime`, the `python` binary or the image's entrypoint can skip all of it. The checks
  catch casual edits to protected files, not a deliberate patch of the verifier.
- **The standard library is not hashed.** Integrity covers the app root and `site-packages` (`purelib`, and
  `platlib` when it differs), not the standard library or `lib-dynload`. Root in the container can drop a
  `sitecustomize.py` or a changed module there. The R53 checks refuse the environment-only routes to a
  different standard library (`PYTHONPLATLIBDIR`, `PYTHONHOME`); a file written into the real one is not
  detected.
- **Files changed after startup validation.** Files are verified once, at start. Code changed or added
  afterwards (verify-then-import) runs until the next restart, and so does code in a module imported later
  from a tree that changed in between.
- **Offline grace trusts the local clock.** While LokSTEP is unreachable, the stored answer is honoured for
  `grace_hours`, judged by the machine's clock (capped by the signed `issued_at`, and refused when the clock
  is moved before it). A clock that is frozen or kept behind, with LokSTEP blocked, keeps the grace window
  open. `LD_PRELOAD` (e.g. libfaketime) is now refused, but a clock faked some other way is not detected.
- **Revocation does not reach offline builds.** Revoking a license, build or signing key takes effect at the
  next answer from LokSTEP. A build that never reaches LokSTEP keeps running on its last valid answer until
  the grace window ends, and a build whose policy needs no license is never asked (D7).
- **Proxy and CA environment variables are honoured.** The HTTP client uses `HTTPS_PROXY`, `NO_PROXY`,
  `SSL_CERT_FILE` and similar variables. Answers are signed and bound to a nonce, build and installation, so
  a hostile proxy or CA can only make LokSTEP look unreachable (the offline-grace case above), never forge a
  valid answer.
- **`PYTHON*` variables off the denylist.** The environment check refuses the `PYTHON*` variables CPython
  3.10-3.14 documents as changing which code is loaded; a name added by a later CPython, or one missed, is
  not refused. That is defence in depth only: under `python -I`, which the guard requires, the interpreter
  ignores every `PYTHON*` variable. A Python process of the image started without `-I` (a helper script, a
  console script) honours them, so start every one as `python -I -B`.
- **Native code and the base image.** `LD_*`, `DYLD_*` and the OpenSSL module variables are refused, and the
  guard requires `python -I -B`. A modified base image (a changed `libc`, `libssl` or `python` binary,
  `/etc/ld.so.preload`), a kernel or container-runtime level hook, or a debugger attached to the process
  cannot be detected from inside it.
- **Import hooks outside the checked paths.** The code-path checks look at `sys.path`, the site directories
  and the environment. Editable installs and other `sys.meta_path` finders that load from outside
  `site-packages` are not inspected; do not ship them in an enforced image.

## Revalidation

A `Revalidator` (started by `validate()` unless `start_revalidator=False`) revalidates on a daemon thread
when the last signed answer's `revalidate_after` comes (24 h from LokSTEP), clamped to between 60 s and 24 h
from now:

- a definitive failure (a verified signed refusal, or LokSTEP's unsigned `LICENSE_INVALID`) calls `on_failure` once;
- while LokSTEP is unreachable it retries with jittered exponential backoff (60 s up to 1 h) and keeps
  running within `grace_hours` of the last success; once that ends it calls `on_failure` with
  `LICENSE_GRACE_EXPIRED`. Dev mode has no grace;
- a success within grace resets the backoff and the grace window.

`RuntimeConfig.on_failure` sets the handler (`guard()` passes its own). The default, `default_on_failure`,
logs at CRITICAL and sends `SIGTERM` to the process (`os.kill(os.getpid(),
SIGTERM)`), the clean-shutdown signal gunicorn, Celery and most process managers handle: a gunicorn worker
stops gracefully, and its replacement is refused when it validates again at boot. `is_validated()` turns
false first. `stop()` is idempotent and the thread never raises: if the loop itself crashes, it calls
`on_failure` with `INTERNAL_ERROR` rather than leave the process validated without revalidation.

## Update check

When the policy enables it, startup posts `{"build_id": ...}` to the manifest's `api.version_check_url`
on a background thread and logs the answer (a newer build as a WARNING, "up to date" as INFO). It is
anonymous: no license key, installation ID or credentials are sent. It never raises and never blocks or
fails startup: a failure is logged as the warning `UPDATE_API_UNAVAILABLE`.
`check_for_update(base_url, path, build_id, http)` is the same check, synchronous, returning an
`UpdateInfo` or None.

## `lokstep.toml`

```toml
[lokstep]
app_id = "1f0c...-uuid"          # must equal the signed manifest's build.app_id
root = "/app"                    # the protected root (default /app)

[integrity]
include = ["**/*"]               # default
exclude = ["media/**", "staticfiles/**", "runtime/**", "logs/**", ".env*"]   # default
protect_site_packages = true     # default: every file of purelib/platlib
platlibdir = "lib"               # default: the image interpreter's sys.platlibdir ("lib64" on Fedora-style builds)
```

Globs are root-relative POSIX paths (`@site-packages/...` and `@platlib/...` for the interpreter library
directories): `*` and `?` never cross `/`, a whole `**` segment matches any depth, `[abc]`/`[!abc]` are
character classes read as `fnmatch` reads them (`!` negates, `^` is a literal, a leading `]` and a leading or
trailing `-` are literals). A class may not contain `/`, and a reversed range (`[z-a]`) is refused. The four signed manifest files are always excluded. CI signs the effective globs, and
startup uses the signed ones, never a later local edit.

**Excludes may not hide importable code** (ruling R35). These are refused, with `BUILD_IDENTITY_INVALID`
from `lokstep.toml`, a failed `lokstep-runtime hash`, and `CHECKSUM_MANIFEST_INVALID` if one ever appears in
a signed checksum manifest:

- any exclude whose last segment can match a file name ending `.py`, `.pyc`, `.pyd`, `.so` or `.pth`:
  `**/*.pyc`, `core/secret_*.py`, `*.so`, `foo.pth`, `*.log*`, `core/*`, `*`;
- any exclude with a segment other than a bare `*`/`**` that matches `__pycache__`: `**/__pycache__/**`;
- whole-tree excludes (`**`, `*/**`, `@site-packages/**`) and subtree excludes whose directory can be a
  bytecode cache (`core/*/**`).

"Can match" is decided exactly over the glob language for all names, non-ASCII ones included (`é*` can
match `éx.py`), case-sensitively. A character class may not contain `/` (`*[./]py` is refused), in includes
and excludes alike. Under
the app root a name starting with `.` does not count (it cannot be imported as a module, so `.env*` is
fine); under `@site-packages/`/`@platlib/` it does (hidden `.pth` files run before Python 3.13), including a
file named just `.pth`. A bare `.py`, `.pyc`, `.pyd` or `.so` names no module and is not refused.

Still allowed: directory subtrees ending `/**` that name a directory (`media/**`, `**/node_modules/**`,
`.venv/**`) and non-importable files (`*.log`, `docs/*.md`).

**No exclude may leave build-time code unhashed** (ruling R36). `lokstep-runtime hash` walks the excluded
and pruned parts of the tree too (without hashing them) and fails, naming the file and the glob, if one
holds an importable file (`*.py`, `*.pyc`, `*.pyd`, `*.so` including `libx.so.1`, `*.pth`) that the
includes would otherwise cover, so `core/**` over a package is refused. Data directories such as
`media/**` and `staticfiles/**` pass because they hold no code at build time. Paths through a directory
whose name starts with `.` are not importable as module names and are not checked (an in-root venv's
site-packages is hashed under `@site-packages/` anyway). Files written into an excluded directory later
are not verified; validation refuses that directory on `sys.path` (above). The residual: an excluded
top-level directory under a root that is on `sys.path` can still be imported as a namespace package
(`import media.x`), but only by code that imports that name.

## CI usage

`lokstep-runtime` has four CI subcommands that talk to `POST /api/v1/ci/builds/...`, and `write-build-json`, which only writes a file. The flow for an image is
`prepare` (before `docker build`) → `hash` + `finalize` (against the built tree) → push →
`register`; `abandon` cleans up a failed run.

```sh
lokstep-runtime prepare --api https://api.example --app-id <uuid> --version 1.2.0 \
  --channel stable --distribution docker --platform linux --architecture amd64 \
  --component server --out lokstep          # writes lokstep/runtime-manifest.json(.sig); prints build_id=...
lokstep-runtime hash --config lokstep.toml > files.json
lokstep-runtime finalize --api https://api.example --build-id <id> --app-id <uuid> \
  --files files.json --out lokstep          # writes lokstep/checksums.json and LokSTEP's .sig
lokstep-runtime register --api https://api.example --build-id <id> --image-repository ghcr.io/org/app \
  --image-digest sha256:... --release-link https://github.com/org/app/releases/1
lokstep-runtime abandon --api https://api.example --build-id <id> --reason "build failed"

# A desktop or mobile artifact instead of an image (see docs/enforced-builds.md):
lokstep-runtime write-build-json --api https://api.example --prepare-out lokstep --channel stable \
  --version 1.2.0 --out client/public/lokstep/build.json
lokstep-runtime register --api https://api.example --build-id <id> --artifact-sha256 sha256:... \
  --download-link https://downloads.example.com/app.dmg --release-link https://github.com/org/app/releases/1
```

- **API URL**: `--api` or `LOKSTEP_API_URL`; a bare https origin (http only for localhost).
- **Credentials**: `LOKSTEP_OIDC_TOKEN` (or `--oidc-token-file`), else `LOKSTEP_CI_KEY` (`lkci_...`).
  If both are present OIDC wins. GitHub OIDC tokens are single use, so mint a fresh one for every
  call; the composite actions do. Tokens are never printed.
- **Manifests** are written as exactly `canonicalize(document)`; their sha256 is printed
  (`runtime_manifest_sha256=`) and compared with the server's.
- **Finalize** builds `checksums.json` (schema 2) from the `hash` output and sends only
  `{algorithm, checksum_manifest_sha256, file_count, runtime_manifest_sha256}`, a few hundred bytes
  whatever the size of the tree. LokSTEP signs the statement `{schema_version: 2, type:
  "checksum_manifest_digest", build_id, algorithm, checksum_manifest_sha256, runtime_manifest_sha256}`
  and the envelope becomes `checksums.json.sig`; `load_checksum_manifest` rebuilds the statement at
  startup and verifies it. Needs LokSTEP 1.2.0 or later and `hash` output from 0.2 (it names `root`). Unless `--no-verify`, the written files are checked with
  `load_runtime_manifest` / `load_checksum_manifest` against the pinned roots (use `--no-verify`
  only for a LokSTEP whose root this release does not pin); a failed check is a hard failure. Files are staged in a temp directory, checked, then moved into
  place atomically; a failed run leaves no manifest files in `--out`.
- **Failures**: any non-2xx answer, connection error or timeout (30 s) exits 1 and prints
  `lokstep-runtime: <error code>: <detail>`. There is no fallback. POSTs are never retried, except
  `abandon` after a connection error (twice).

Composite actions (`.github/actions/{prepare,hash,finalize,register,abandon,build-json}`) wrap these. All but `hash` and `build-json` need
`permissions: id-token: write` (or a `ci_key` input), install the runtime from the same ref as the
action (never from PyPI: there is no `runtime_version` input), and take `audience` (default: `api_url`, must equal the
backend's `GITHUB_OIDC_AUDIENCE`).

The actions install into a per-ref venv under `$RUNNER_TEMP` (reused only if
`lokstep-runtime --version` matches), from the hash-locked
`.github/actions/scripts/runtime-requirements.txt` (`pip install --require-hashes`, then the package
with `--no-deps`) in a step that holds no secrets. Refresh the lock with Python 3.11 and pip-tools:
`pip-compile --generate-hashes --allow-unsafe --no-annotate --strip-extras -o runtime-requirements.txt runtime-requirements.in`
(run in `.github/actions/scripts`). The runtime itself is the SDK checkout the action runs from: the build
workflow checks the SDK out at the commit named by its OIDC token's `job_workflow_sha` claim (or at the
immutable `actions_ref` tag on the CI-key path), so it is pinned by a git commit. The PyPI mode was removed:
the runtime is not published there, and a by-name install would run with the CI credentials one step later.

```yaml
- id: prepare
  uses: loknuslabs/lokstep-sdk/.github/actions/prepare@<ref>
  with: {api_url: "https://api.example", app_id: "<uuid>", version: "1.2.0", channel: stable, architecture: amd64, component: server}
# outputs: build_id, manifest_dir, runtime_manifest_sha256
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
ENV PYTHONDONTWRITEBYTECODE=1
```

Run `compileall` before `lokstep-runtime hash`; `hash` fails if `lokstep_runtime` is not installed
in the interpreter's `site-packages`, or if it finds sourceless `.pyc` files.

## Root keys

This release trusts one root, `root-staging-2026`: the dev LokSTEP at `https://api.lokstep.net`, the only
instance running. Every build signed there is trusted, in production deployments too. A manifest from any
other root is refused with `KEY_CERTIFICATE_INVALID` (fail closed). Production LokSTEP is disabled and has no
root yet; a later release will add its root and drop the dev one.

To add a root, edit `PRODUCTION_ROOTS` in `src/lokstep_runtime/manifest/keyring.py` with the root's kid, the
standard base64 of its raw 32-byte public key, its environment and its API origin(s), check it against a
manifest that instance signed, then release a new `runtime-vX.Y.Z`. The module docstring has the exact entry.

Other roots are trusted only through an override file passed to
`load_keyring(path, allow_override=True)`. The runtime allows the override (from `LOKSTEP_RUNTIME_KEYRING`)
only while the in-process flag `_testing.ALLOW_KEYRING_OVERRIDE` is set, which only tests and the pytest
plugin do; dev mode uses the production keyring. It logs a loud warning when the override is used:

```json
{"roots": [{"kid": "staging-root-1", "public_key": "<base64>", "environment": "staging",
            "api_origins": ["https://staging-api.example"]}]}
```

Each root is bound to its `api_origins`: a manifest whose `api.base_url` origin is not one of its root's
origins is refused with `MANIFEST_SIGNATURE_INVALID`. `api.base_url` must be a bare origin (an empty path or `/`,
no query, fragment or user info), so LokSTEP's `ENFORCEMENT_RUNTIME_API_BASE_URL` must be one too. Request URLs
are built from the verified `ApiConfig.origin` plus the fixed paths (`ApiConfig.license_validation_url`,
`ApiConfig.version_check_url`).

## Licensing

`LicenseClient.from_manifest(manifest, keyring)` posts to the manifest's verified
`api.license_validation_url` with a fresh nonce, and accepts an answer only when it is signed under a
pinned root bound to that origin, for this app, and echoes the nonce, build ID and installation ID it
was sent. Requests time out after 10 s and never follow redirects. The license key comes from
`LOKSTEP_LICENSE_KEY` only and appears in logs and errors as its last 4 characters at most.

| LokSTEP's answer | Outcome |
|---|---|
| a signed success | valid; the response is stored |
| a signed refusal (`LICENSE_INVALID`, `LICENSE_REVOKED`, `BUILD_IDENTITY_INVALID`, `BUILD_REVOKED`, `ACTIVATION_LIMIT_REACHED`, `DEV_MODE_LICENSE_REQUIRED`) | refused at once; the stored response is dropped |
| LokSTEP's one unsigned answer, `{"payload": {"valid": false, "error": "LICENSE_INVALID"}}` | `LICENSE_RESPONSE_INVALID`, refused at once |
| anything else: connection error, timeout, 3xx, 408, 429, 5xx, any other 2xx, HTML or other non-JSON, an unsigned body, a signature or chain that does not verify, a wrong nonce, build, installation or app, a signed success on a non-200 status, a body over 64 KiB | unreachable: offline grace |

Only answers LokSTEP authenticated are definitive. An on-path attacker (a captive portal, proxy or
WAF) can always make LokSTEP unreachable by dropping traffic, so counting their garbage as an outage
gives them nothing more; counting it as a refusal would let one middlebox stop the whole fleet. A
forged "valid" is never accepted: it can only fall back to the answer this deployment stored from
LokSTEP itself, within `grace_hours`.

`validate_with_grace(client, store, ...)` falls back to the stored response while LokSTEP is unreachable,
for up to the build's `grace_hours` after it was received. It re-verifies the stored signature every time
and refuses when the stored response is for another build or installation, or when the local clock is
more than 5 minutes earlier than the stored response (a rolled-back clock). `grace_hours = 0` never falls
back, and dev mode always uses 0.

The installation ID and the stored response live in an `InstallationStore`. `FileInstallationStore(path)`
keeps them in a directory (mode 0600 files); point every replica at the same volume so they share one
installation ID, and so one activation.

## Dev mode

`LOKSTEP_DEV_MODE=1` with **no** manifest file in `/app/lokstep/` is dev mode (a built image always has
its manifests, so the variable changes nothing there). Dev mode:

- skips integrity and the code-path checks (there is nothing signed to check against);
- still requires a **development** license key in `LOKSTEP_LICENSE_KEY`, validated online against the
  production API (`PRODUCTION_API_ORIGIN`) and the production keyring; any other key is
  `DEV_MODE_LICENSE_REQUIRED`. No environment variable changes the origin or the keyring;
- has no offline grace: LokSTEP unreachable is `LICENSE_GRACE_EXPIRED`;
- logs a loud `LOKSTEP DEV MODE` warning on every start.

## Django

Install `loknuslabs-lokstep-runtime[django]` and add the app (label `lokstep_runtime`, one table
`lokstep_runtime_installation`):

```python
INSTALLED_APPS = [..., "lokstep_runtime.django"]
LOKSTEP_RUNTIME_DB_ALIAS = "default"  # optional: the database that holds the installation row
```

**Container entrypoint** (and the `init`/migration role), in this order:

```bash
cd /app                                                     # the protected root
python -I -B -m lokstep_runtime validate --django           # needs DJANGO_SETTINGS_MODULE
python manage.py migrate                                    # the app's migrations, only after validation
exec python -I -B -m gunicorn --chdir /app myproject.wsgi:application ...
# or: exec python -I -B -m uvicorn --app-dir /app myproject.asgi:application ...
# or: exec python -I -B -m celery --workdir /app -A myproject worker ...
```

Start the servers through `python -I -B -m`, never their console scripts (`exec gunicorn ...` runs an
unisolated interpreter that honours `PYTHON*` variables and imports from the working directory before the
guard runs); the guard refuses a process without `-I -B`. Under `-I` the working directory is not on
`sys.path`, so the app must be put there explicitly, always as the protected root:

- **gunicorn** adds `--chdir` (default: the working directory) to `sys.path`; pass `--chdir /app`.
- **uvicorn** adds `--app-dir` (default: the working directory); pass `--app-dir /app`.
- **celery** puts the working directory on `sys.path` only while it imports the `-A` module, so the
  Django setup and task imports that follow would fail. Insert the project root in the module `-A` names
  (`myproject/celery.py`), before anything else:

  ```python
  import os, sys

  ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # /app
  # Unconditionally: Celery's own (temporary) entry is the same path and is removed after this import.
  sys.path.insert(0, ROOT)
  ```

  `--workdir /app` only changes directory. `PYTHONPATH` is refused, so it is not an option.

`validate --django` checks the manifests, code paths and integrity first, with no Django setup and no
database (the app's code is not imported yet). Only if the policy requires licensing does it put the
verified app root on `sys.path`, run `django.setup()` and `migrate lokstep_runtime` (the runtime's own
migration, never the app's), and validate the license with the installation ID kept in the database: every
replica sharing the database shares one ID, and concurrent first starts converge on one row.
`manage.py lokstep_validate` does the same for projects that prefer `manage.py` (Django and the project's
apps are then imported before integrity is checked).

**Long-running processes** call the guard, which refuses (`SystemExit(2)`) unless the interpreter was
started with `-I -B` (`sys.flags.isolated`, `sys.flags.dont_write_bytecode`), then validates in-process
(including the environment and interpreter checks above), starts the license revalidator and raises
`SystemExit(code)` on a refusal:

```python
# wsgi.py / asgi.py, before get_wsgi_application() / get_asgi_application()
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")
from lokstep_runtime.django import guard

guard()

# gunicorn.conf.py (needed with --preload; harmless without)
from lokstep_runtime.django import post_fork

# celery.py
from celery.signals import worker_init, worker_process_init
from lokstep_runtime.django import celery_worker_init, celery_worker_process_init

worker_init.connect(celery_worker_init)
worker_process_init.connect(celery_worker_process_init)
```

Only a validation the guard itself ran counts: setting `is_validated()` some other way does not satisfy it.
A revalidator thread does not survive `fork()`, so a child of a validated parent (gunicorn `--preload`,
Celery prefork) starts its own from the parent's state, through an `os.register_at_fork` handler and the
hooks above. When the license stops being valid the revalidator logs at CRITICAL and sends `SIGTERM` to its
process; pass `guard(on_failure=...)` to change that. Configure a `lokstep_runtime` logger in `LOGGING` so a
`disable_existing_loggers` setting does not hide these lines.

## Tests in apps that use the runtime

The package registers a pytest plugin (`pytest11` entry point `lokstep_runtime`). Inside a pytest process
it makes `startup.validate()` (and `guard()`) succeed at once without any I/O, lets
`LOKSTEP_RUNTIME_KEYRING` add a throwaway test root, and exports `LOKSTEP_RUNTIME_DISABLED_FOR_TESTS=1`.
The bypass is an in-process flag that only pytest loading the plugin sets, and it holds only while
`_pytest` is imported: no environment variable can disable validation in production. Opt out with
`-p no:lokstep_runtime` (this package's own suite does, to test the orchestrator for real).

## Development

```bash
python3.11 -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/ruff check src tests
.venv/bin/ruff format --check src tests
.venv/bin/pytest
```

`[dev]` and `[test]` include Django for `tests/test_django_adapter.py` (a minimal project in
`tests/django_project`, on SQLite files); without Django that module is skipped and the rest of the suite
never imports it.

`tests/vectors/canonical.json` must stay byte-identical to `lokstep-services/tests/enforcement/vectors/canonical.json`.
CI compares the two (see `docs/development.md` in the repository root). `tests/helpers.py` builds signed
manifests the way LokSTEP does, with throwaway keys.

### Local end-to-end run (real LokSTEP, no Docker)

`scripts/e2e_local.sh` (repository root) runs `tests/e2e_local/` against the real backend: it starts
`lokstep-services` with `configuration.e2e_settings` on `http://127.0.0.1:<free port>` (throwaway SQLite DB,
root key, Fernet keys), seeds an app, an app CI key and license keys, then for each scenario builds a small
tree through the real CLI (`prepare` → `hash` → `finalize` → `register`) and starts it in a separate process.
It covers scenarios A–E, startup grace (D18), the activation limit, two replicas sharing one activation and
build revocation, and stops only the server it started.

```bash
LOKSTEP_E2E_BACKEND_DIR=../lokstep-services \
LOKSTEP_E2E_BACKEND_PYTHON=../lokstep-services/venv/bin/python \
scripts/e2e_local.sh            # LOKSTEP_E2E_KEEP=1 keeps the run directory (DB, server log)
```

The default `pytest` run skips `tests/e2e_local/` (it is collected only with `LOKSTEP_E2E_LOCAL=1`). The
harness builds a minimal "image" venv (a plain copy of the runtime and its dependency closure, since the dev
venv installs the runtime editable), mounts each tree at one image root per run, and starts the server with
that root in place of `/app`; see the module docstrings in `tests/e2e_local/`.
