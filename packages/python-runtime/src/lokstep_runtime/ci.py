"""CI subcommands of ``lokstep-runtime``: ``prepare``, ``finalize``, ``register``, ``abandon`` and
``write-build-json``.

All but the last call the LokSTEP CI API (``/api/v1/ci/builds/...``) and write the signed
manifests into the image build context. ``write-build-json`` is local: it writes the
``build.json`` that a desktop, web or mobile app carries to know its own build. Rules:

- Credentials: ``Authorization: GitHubOIDC <jwt>`` from ``LOKSTEP_OIDC_TOKEN`` or
  ``--oidc-token-file``, else ``Authorization: Api-Key lkci_...`` from ``LOKSTEP_CI_KEY``. When
  both are present OIDC wins. GitHub OIDC tokens are single use (``jti``): mint a fresh one for
  every call. A credential is never printed or logged.
- Fail closed: any non-2xx answer, connection error, timeout or malformed answer exits 1 with
  ``lokstep-runtime: <code>: <detail>``. There is no fallback.
- POSTs are never retried automatically (a retry could repeat a side effect). The one exception
  is ``abandon`` after a *connection* error: it is idempotent for the backend's purposes and the
  request may never have arrived. (An OIDC token that did arrive is refused as replayed, which
  fails closed.)
- Manifests are written as exactly ``canonicalize(document)``, no trailing newline, and their
  sha256 is checked against the server's value. Unless ``--no-verify``, the written files are
  also verified with the package's own loaders against the production keyring.
- ``finalize`` builds ``checksums.json`` (schema 2) itself from the ``hash`` output and sends only
  its SHA-256, the file count and the runtime manifest's SHA-256: a few hundred bytes whatever the
  size of the image. LokSTEP answers with an envelope over the checksum digest statement.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import re
import shutil
import tempfile
import uuid
from collections.abc import Mapping
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import httpx

from lokstep_runtime.errors import EXIT_CONFIG
from lokstep_runtime.manifest import (
    canonicalize,
    load_checksum_manifest,
    load_runtime_manifest,
    parse_strict_json,
)
from lokstep_runtime.manifest.keyring import origin_of
from lokstep_runtime.manifest.loader import CHECKSUM_MANIFEST_SCHEMA_VERSION, HASH_ALGORITHM

TIMEOUT_SECONDS = 30.0
ABANDON_CONNECT_RETRIES = 2
API_URL_ENV_VAR = "LOKSTEP_API_URL"
OIDC_TOKEN_ENV_VAR = "LOKSTEP_OIDC_TOKEN"
CI_KEY_ENV_VAR = "LOKSTEP_CI_KEY"
EXIT_CI_FAILURE = 1
# The most files LokSTEP accepts in a finalize's file_count.
MAX_FILES = 200_000
# The most download links LokSTEP accepts for one build.
MAX_DOWNLOAD_LINKS = 50
BUILD_JSON_SCHEMA = 1
_LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}
_MAX_DETAIL = 500
_ARTIFACT_SHA256 = re.compile(r"\Asha256:[0-9a-f]{64}\Z")
_STATUS = re.compile(r"\A[a-z_]{1,32}\Z")
_MANIFEST_FILES = (
    "runtime-manifest.json",
    "runtime-manifest.json.sig",
    "checksums.json",
    "checksums.json.sig",
)

# Tests set this to an ``httpx.MockTransport``.
HTTP_TRANSPORT: httpx.BaseTransport | None = None


class CIError(Exception):
    """A CI failure: printed as ``lokstep-runtime: <code>: <detail>``, exit 1."""

    exit_code = EXIT_CI_FAILURE

    def __init__(self, code: str, detail: str):
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


class CIFlagError(CIError):
    """Flags that don't go together: exit 4, like argparse's own usage errors in this CLI."""

    exit_code = EXIT_CONFIG

    def __init__(self, detail: str):
        super().__init__("USAGE", detail)


def api_base(value: str | None, env: Mapping[str, str]) -> str:
    url = value or env.get(API_URL_ENV_VAR) or ""
    if not url:
        raise CIError("USAGE", f"--api URL (or {API_URL_ENV_VAR}) is required")
    try:
        origin = origin_of(url)
    except ValueError as error:
        raise CIError("USAGE", f"invalid --api URL: {error}") from None
    if urlsplit(url).path not in ("", "/"):
        raise CIError("USAGE", "--api must be a bare origin (no path)")
    parts = urlsplit(origin)
    if parts.scheme != "https" and parts.hostname not in _LOCAL_HOSTS:
        raise CIError("USAGE", "--api must be https (http is allowed only for localhost)")
    return origin


def auth_header(token_file: str | None, env: Mapping[str, str]) -> str:
    """``GitHubOIDC <jwt>`` if an OIDC token is given, else ``Api-Key <key>``; OIDC wins."""
    token = ""
    if token_file:
        try:
            token = Path(token_file).read_text(encoding="utf-8").strip()
        except OSError as error:
            raise CIError("USAGE", f"cannot read --oidc-token-file: {error.strerror}") from None
        if not token:
            raise CIError("USAGE", "--oidc-token-file is empty")
    token = token or (env.get(OIDC_TOKEN_ENV_VAR) or "").strip()
    if token:
        return f"GitHubOIDC {token}"
    key = (env.get(CI_KEY_ENV_VAR) or "").strip()
    if key:
        return f"Api-Key {key}"
    raise CIError(
        "USAGE",
        f"no credential: set {OIDC_TOKEN_ENV_VAR} (or --oidc-token-file) or {CI_KEY_ENV_VAR}",
    )


def _clean(text: Any) -> str:
    return str(text).replace("\r", " ").replace("\n", " ")[:_MAX_DETAIL]


def _post(
    base: str, path: str, header: str, body: dict, *, connect_retries: int = 0
) -> httpx.Response:
    attempts = connect_retries + 1
    for attempt in range(attempts):
        try:
            with httpx.Client(
                transport=HTTP_TRANSPORT, timeout=TIMEOUT_SECONDS, follow_redirects=False
            ) as client:
                response = client.post(base + path, json=body, headers={"Authorization": header})
            break
        except httpx.ConnectError as error:
            if attempt + 1 == attempts:
                raise CIError("CI_UNREACHABLE", _clean(type(error).__name__)) from None
        except httpx.HTTPError as error:  # timeouts and the rest: never retried
            raise CIError("CI_UNREACHABLE", _clean(type(error).__name__)) from None
    if not 200 <= response.status_code < 300:
        raise _http_error(response)
    return response


def _http_error(response: httpx.Response) -> CIError:
    code, detail = f"HTTP_{response.status_code}", ""
    try:
        data = response.json()
    except ValueError:
        data = None
    if isinstance(data, dict):
        if isinstance(data.get("error"), str):
            code = data["error"]
        extra = {k: v for k, v in data.items() if k != "error"}
        detail = json.dumps(extra, sort_keys=True) if extra else ""
    return CIError(code, _clean(detail or f"HTTP {response.status_code}"))


def _json_object(response: httpx.Response, *keys: str) -> dict:
    try:
        data = response.json()
    except ValueError:
        data = None
    if not isinstance(data, dict) or any(key not in data for key in keys):
        raise CIError("CI_BAD_RESPONSE", "the server's answer is not the expected JSON")
    return data


def _uuid(value: Any, what: str, code: str = "USAGE") -> str:
    """A canonical lowercase UUID string, or a CIError: it goes into URLs and output lines."""
    try:
        text = str(value)
        parsed = str(uuid.UUID(text))
    except (ValueError, AttributeError, TypeError):
        raise CIError(code, f"{what} is not a UUID") from None
    if text.lower().replace("-", "") != parsed.replace("-", "") or "\n" in text:
        raise CIError(code, f"{what} is not a UUID")
    return parsed


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _remove_stale(out: Path, names: tuple[str, ...]) -> None:
    for name in names:
        with contextlib.suppress(FileNotFoundError):
            (out / name).unlink()


@contextlib.contextmanager
def _staging(out: Path):
    """
    A temp directory inside ``out`` (same filesystem): files are written and verified there, then
    moved into place with ``os.replace`` by ``publish``. On any failure nothing is left in ``out``
    (the staging directory is removed, and ``out`` too when this call created it).
    """
    created = not out.exists()
    out.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".lokstep-stage-", dir=out))
    try:
        yield stage
    except BaseException:
        shutil.rmtree(stage, ignore_errors=True)
        if created:
            with contextlib.suppress(OSError):
                out.rmdir()
        raise
    shutil.rmtree(stage, ignore_errors=True)


def _publish(stage: Path, out: Path, names: tuple[str, ...]) -> None:
    for name in names:
        os.replace(stage / name, out / name)


def _stage_signed(stage: Path, name: str, document: Any, signature: Any) -> str:
    body = canonicalize(document)
    (stage / name).write_bytes(body)
    (stage / f"{name}.sig").write_bytes(canonicalize(signature))
    return _sha256(body)


def prepare(args, env: Mapping[str, str], keyring_factory) -> dict[str, str]:
    base = api_base(args.api, env)
    header = auth_header(args.oidc_token_file, env)
    app_id = _uuid(args.app_id, "--app-id")
    body: dict[str, Any] = {
        "app_id": app_id,
        "version": args.version,
        "channel": args.channel,
        "distribution": args.distribution,
        "platform": args.platform,
        "architecture": args.architecture,
        "component": args.component,
    }
    if args.promoted_from:
        body["promoted_from"] = _uuid(args.promoted_from, "--promoted-from")
    metadata = {
        key: env[var]
        for key, var in (
            ("source_repository", "GITHUB_REPOSITORY"),
            ("source_ref", "GITHUB_REF"),
            ("source_sha", "GITHUB_SHA"),
            ("workflow", "GITHUB_WORKFLOW"),
            ("run_id", "GITHUB_RUN_ID"),
        )
        if env.get(var)
    }
    if metadata:
        body["metadata"] = metadata
    out = Path(args.out)
    _remove_stale(out, _MANIFEST_FILES)  # never leave a previous build's files behind
    data = _json_object(
        _post(base, "/api/v1/ci/builds/prepare/", header, body),
        "build_id",
        "runtime_manifest",
        "runtime_manifest_sig",
    )
    build_id = _uuid(data["build_id"], "the server's build_id", "CI_BAD_RESPONSE")
    names = ("runtime-manifest.json", "runtime-manifest.json.sig")
    with _staging(out) as stage:
        digest = _stage_signed(
            stage, names[0], data["runtime_manifest"], data["runtime_manifest_sig"]
        )
        expected = data.get("runtime_manifest_sha256")
        if expected is not None and expected != digest:
            raise CIError(
                "MANIFEST_SHA_MISMATCH",
                f"written manifest sha256 {digest} differs from the server's {_clean(expected)}",
            )
        if not args.no_verify:
            load_runtime_manifest(stage, keyring_factory(), app_id)
        _publish(stage, out, names)
    return {"build_id": build_id, "runtime_manifest_sha256": digest}


def finalize(args, env: Mapping[str, str], keyring_factory) -> dict[str, str]:
    base = api_base(args.api, env)
    header = auth_header(args.oidc_token_file, env)
    build_id = _uuid(args.build_id, "--build-id")
    app_id = _uuid(args.app_id, "--app-id") if args.app_id else None
    out = Path(args.out)
    try:
        manifest_bytes = (out / "runtime-manifest.json").read_bytes()
        signature_bytes = (out / "runtime-manifest.json.sig").read_bytes()
    except OSError:
        raise CIError(
            "USAGE", f"{out / 'runtime-manifest.json'} not found: run prepare first"
        ) from None
    manifest_sha = args.runtime_manifest_sha256 or _sha256(manifest_bytes)
    checksums = _checksum_manifest(args.files, build_id)
    checksums_bytes = canonicalize(checksums)
    checksums_sha = _sha256(checksums_bytes)
    body = {
        "algorithm": checksums["algorithm"],
        "checksum_manifest_sha256": checksums_sha,
        "file_count": len(checksums["files"]),
        "runtime_manifest_sha256": manifest_sha,
    }
    names = ("checksums.json", "checksums.json.sig")
    _remove_stale(out, names)
    data = _json_object(
        _post(base, f"/api/v1/ci/builds/{build_id}/finalize/", header, body),
        "checksum_manifest_sig",
    )
    expected = data.get("checksum_manifest_sha256")
    if expected is not None and expected != checksums_sha:
        raise CIError(
            "MANIFEST_SHA_MISMATCH",
            f"written checksums sha256 {checksums_sha} differs from the server's "
            f"{_clean(expected)}",
        )
    with _staging(out) as stage:
        # The loaders take a directory: stage the runtime manifest next to the new checksums.
        (stage / "runtime-manifest.json").write_bytes(manifest_bytes)
        (stage / "runtime-manifest.json.sig").write_bytes(signature_bytes)
        (stage / names[0]).write_bytes(checksums_bytes)
        (stage / names[1]).write_bytes(canonicalize(data["checksum_manifest_sig"]))
        if not args.no_verify:
            keyring = keyring_factory()
            runtime = load_runtime_manifest(stage, keyring, app_id)
            load_checksum_manifest(stage, keyring, runtime)
        _publish(stage, out, names)
    return {"build_id": build_id, "checksum_manifest_sha256": checksums_sha}


def _checksum_manifest(files_path: str, build_id: str) -> dict:
    """``checksums.json`` (schema 2) for ``build_id``, from ``lokstep-runtime hash`` output."""
    try:
        hashed = parse_strict_json(Path(files_path).read_bytes())
    except (OSError, ValueError) as error:
        raise CIError("USAGE", f"cannot read --files: {_clean(error)}") from None
    if (
        not isinstance(hashed, dict)
        or not isinstance(hashed.get("files"), dict)
        or not isinstance(hashed.get("root"), str)
        or not hashed["root"].startswith("/")
    ):
        raise CIError(
            "USAGE",
            "--files must be the output of 'lokstep-runtime hash' (0.2 or later: it names a root)",
        )
    algorithm = hashed.get("algorithm", HASH_ALGORITHM)
    if algorithm != HASH_ALGORITHM:
        raise CIError("USAGE", f"--files uses algorithm {_clean(algorithm)}, not {HASH_ALGORITHM}")
    if len(hashed["files"]) > MAX_FILES:
        raise CIError("USAGE", f"--files lists more than {MAX_FILES} files")
    return {
        "schema_version": CHECKSUM_MANIFEST_SCHEMA_VERSION,
        "build_id": build_id,
        "algorithm": algorithm,
        "root": hashed["root"],
        "include": list(hashed.get("include", [])),
        "exclude": list(hashed.get("exclude", [])),
        "files": hashed["files"],
    }


def _register_target(args) -> dict[str, Any]:
    """What was built: a pushed image, or a desktop/mobile artifact and where to download it."""
    image = {
        "--image-repository": args.image_repository,
        "--image-digest": args.image_digest,
        "--image-index-digest": args.image_index_digest,
    }
    links = args.download_link or []
    if len(links) > MAX_DOWNLOAD_LINKS:
        raise CIFlagError(f"at most {MAX_DOWNLOAD_LINKS} --download-link are allowed")
    if args.artifact_sha256:
        given = [flag for flag, value in image.items() if value]
        if given:
            raise CIFlagError(f"--artifact-sha256 can't be used with {', '.join(given)}")
        if not _ARTIFACT_SHA256.match(args.artifact_sha256):
            raise CIFlagError("--artifact-sha256 must be sha256:<64 lowercase hex characters>")
        if not links:
            raise CIFlagError("--artifact-sha256 needs at least one --download-link")
        return {"artifact_sha256": args.artifact_sha256, "download_links": list(links)}
    missing = [flag for flag in ("--image-repository", "--image-digest") if not image[flag]]
    if missing:
        raise CIFlagError(f"{', '.join(missing)} required (or --artifact-sha256 for an artifact)")
    target: dict[str, Any] = {
        "image_repository": args.image_repository,
        "image_digest": args.image_digest,
    }
    if args.image_index_digest:
        target["image_index_digest"] = args.image_index_digest
    if links:
        target["download_links"] = list(links)
    return target


def register(args, env: Mapping[str, str], keyring_factory) -> dict[str, str]:
    target = _register_target(args)
    base = api_base(args.api, env)
    header = auth_header(args.oidc_token_file, env)
    build_id = _uuid(args.build_id, "--build-id")
    body: dict[str, Any] = {**target, "release_link": args.release_link}
    if args.release_notes_file:
        try:
            body["release_notes"] = Path(args.release_notes_file).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            raise CIError("USAGE", f"cannot read --release-notes-file: {_clean(error)}") from None
    data = _json_object(
        _post(base, f"/api/v1/ci/builds/{build_id}/register/", header, body), "status"
    )
    status = data["status"]
    if not isinstance(status, str) or not _STATUS.match(status):
        raise CIError("CI_BAD_RESPONSE", "the server's status is malformed")
    return {"build_id": build_id, "status": status}


def abandon(args, env: Mapping[str, str], keyring_factory) -> dict[str, str]:
    base = api_base(args.api, env)
    header = auth_header(args.oidc_token_file, env)
    build_id = _uuid(args.build_id, "--build-id")
    body = {"reason": args.reason} if args.reason else {}
    _post(
        base,
        f"/api/v1/ci/builds/{build_id}/abandon/",
        header,
        body,
        connect_retries=ABANDON_CONNECT_RETRIES,
    )
    return {"build_id": build_id, "status": "abandoned"}


def write_build_json(args, env: Mapping[str, str], keyring_factory) -> dict[str, str]:
    """
    ``build.json`` for an app that isn't a LokSTEP-enforced image: who it is and whom to ask about
    updates. The IDs come from the runtime manifest ``prepare`` wrote (and verified).
    """
    base = api_base(args.api, env)
    path = Path(args.prepare_out) / "runtime-manifest.json"
    try:
        manifest = parse_strict_json(path.read_bytes())
    except OSError:
        raise CIError("USAGE", f"{path} not found: run prepare first") from None
    except ValueError as error:
        raise CIError("USAGE", f"cannot read {path}: {_clean(error)}") from None
    build = manifest.get("build") if isinstance(manifest, dict) else None
    if not isinstance(build, dict):
        raise CIError("USAGE", f"{path} is not a runtime manifest")
    for flag, key in (("--channel", "channel"), ("--version", "version")):
        if getattr(args, key) != build.get(key):
            raise CIError(
                "USAGE",
                f"{flag} {_clean(getattr(args, key))} is not what prepare was given "
                f"({_clean(build.get(key))})",
            )
    document = {
        "schema": BUILD_JSON_SCHEMA,
        "app_id": _uuid(build.get("app_id"), "the manifest's app_id"),
        "build_id": _uuid(build.get("id"), "the manifest's build id"),
        "api_url": base,
        "channel": args.channel,
        "version": args.version,
    }
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
    return {"build_id": document["build_id"], "build_json": str(out)}


def add_parsers(commands) -> None:
    def common(parser, *, build_id: bool = True) -> None:
        parser.add_argument("--api", help=f"LokSTEP API origin (default ${API_URL_ENV_VAR})")
        parser.add_argument(
            "--oidc-token-file",
            help=f"file holding a fresh GitHub OIDC token (default ${OIDC_TOKEN_ENV_VAR})",
        )
        if build_id:
            parser.add_argument("--build-id", required=True)

    p = commands.add_parser("prepare", help="CI: resolve policy and sign the runtime manifest")
    common(p, build_id=False)
    for name in (
        "app-id",
        "version",
        "channel",
        "distribution",
        "platform",
        "architecture",
        "component",
    ):
        p.add_argument(f"--{name}", required=True)
    p.add_argument("--promoted-from")
    p.add_argument("--out", required=True, help="directory for runtime-manifest.json(.sig)")
    p.add_argument("--no-verify", action="store_true", help="skip verifying the written files")

    f = commands.add_parser(
        "finalize", help="CI: write checksums.json and have LokSTEP sign its digest"
    )
    common(f)
    f.add_argument("--app-id", help="expected app ID (required unless --no-verify)")
    f.add_argument("--files", required=True, help="output of 'lokstep-runtime hash'")
    f.add_argument("--out", required=True, help="the directory 'prepare' wrote to")
    f.add_argument("--runtime-manifest-sha256", help="default: sha256 of OUT/runtime-manifest.json")
    f.add_argument("--no-verify", action="store_true", help="skip verifying the written files")

    r = commands.add_parser(
        "register", help="CI: register the pushed image, or a desktop or mobile artifact"
    )
    common(r)
    r.add_argument("--image-repository", help="with --image-digest, for a Docker image")
    r.add_argument("--image-digest")
    r.add_argument("--image-index-digest")
    r.add_argument(
        "--artifact-sha256",
        help="sha256:<hex> of a desktop or mobile artifact (no image)",
    )
    r.add_argument("--release-link", required=True)
    r.add_argument("--release-notes-file")
    r.add_argument(
        "--download-link", action="append", help="repeatable; required with --artifact-sha256"
    )

    a = commands.add_parser("abandon", help="CI: abandon a prepared or finalized build")
    common(a)
    a.add_argument("--reason")

    b = commands.add_parser(
        "write-build-json", help="CI: write the build.json an app carries for its update checks"
    )
    b.add_argument("--api", help=f"LokSTEP API origin (default ${API_URL_ENV_VAR})")
    b.add_argument("--prepare-out", required=True, help="the directory 'prepare' wrote to")
    b.add_argument("--channel", required=True)
    b.add_argument("--version", required=True)
    b.add_argument("--out", required=True, help="the build.json file to write")


HANDLERS = {
    "prepare": prepare,
    "finalize": finalize,
    "register": register,
    "abandon": abandon,
    "write-build-json": write_build_json,
}


def run(args, keyring_factory) -> int:
    """Run a CI subcommand: key=value lines on stdout, exit 1 on any ``CIError``."""
    if args.command == "finalize" and not args.no_verify and not args.app_id:
        raise CIError("USAGE", "finalize needs --app-id (or --no-verify)")
    result = HANDLERS[args.command](args, os.environ, keyring_factory)
    for key, value in result.items():
        print(f"{key}={value}")
    return 0
