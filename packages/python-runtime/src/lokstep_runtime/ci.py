"""CI subcommands of ``lokstep-runtime``: ``prepare``, ``finalize``, ``register``, ``abandon``.

They call the LokSTEP CI API (``/api/v1/ci/builds/...``) and write the signed manifests into the
image build context. Rules:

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
"""

from __future__ import annotations

import hashlib
import json
import os
from collections.abc import Mapping
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import httpx

from lokstep_runtime.manifest import (
    canonicalize,
    load_checksum_manifest,
    load_runtime_manifest,
    parse_strict_json,
)
from lokstep_runtime.manifest.keyring import origin_of

TIMEOUT_SECONDS = 30.0
ABANDON_CONNECT_RETRIES = 2
API_URL_ENV_VAR = "LOKSTEP_API_URL"
OIDC_TOKEN_ENV_VAR = "LOKSTEP_OIDC_TOKEN"
CI_KEY_ENV_VAR = "LOKSTEP_CI_KEY"
EXIT_CI_FAILURE = 1
_LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}
_MAX_DETAIL = 500

# Tests set this to an ``httpx.MockTransport``.
HTTP_TRANSPORT: httpx.BaseTransport | None = None


class CIError(Exception):
    """A CI failure: printed as ``lokstep-runtime: <code>: <detail>``, exit 1."""

    def __init__(self, code: str, detail: str):
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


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


def _write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _write_signed(out: Path, name: str, document: Any, signature: Any) -> str:
    body = canonicalize(document)
    _write(out / name, body)
    _write(out / f"{name}.sig", canonicalize(signature))
    return _sha256(body)


def prepare(args, env: Mapping[str, str], keyring_factory) -> dict[str, str]:
    base = api_base(args.api, env)
    header = auth_header(args.oidc_token_file, env)
    body: dict[str, Any] = {
        "app_id": args.app_id,
        "version": args.version,
        "channel": args.channel,
        "distribution": args.distribution,
        "platform": args.platform,
        "architecture": args.architecture,
        "component": args.component,
    }
    if args.promoted_from:
        body["promoted_from"] = args.promoted_from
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
    data = _json_object(
        _post(base, "/api/v1/ci/builds/prepare/", header, body),
        "build_id",
        "runtime_manifest",
        "runtime_manifest_sig",
    )
    out = Path(args.out)
    digest = _write_signed(
        out, "runtime-manifest.json", data["runtime_manifest"], data["runtime_manifest_sig"]
    )
    expected = data.get("runtime_manifest_sha256")
    if expected is not None and expected != digest:
        raise CIError(
            "MANIFEST_SHA_MISMATCH",
            f"written manifest sha256 {digest} differs from the server's {_clean(expected)}",
        )
    if not args.no_verify:
        load_runtime_manifest(out, keyring_factory(), args.app_id)
    return {"build_id": str(data["build_id"]), "runtime_manifest_sha256": digest}


def finalize(args, env: Mapping[str, str], keyring_factory) -> dict[str, str]:
    base = api_base(args.api, env)
    header = auth_header(args.oidc_token_file, env)
    out = Path(args.out)
    try:
        manifest_bytes = (out / "runtime-manifest.json").read_bytes()
    except OSError:
        raise CIError(
            "USAGE", f"{out / 'runtime-manifest.json'} not found: run prepare first"
        ) from None
    manifest_sha = args.runtime_manifest_sha256 or _sha256(manifest_bytes)
    try:
        hashed = parse_strict_json(Path(args.files).read_bytes())
    except (OSError, ValueError) as error:
        raise CIError("USAGE", f"cannot read --files: {_clean(error)}") from None
    if not isinstance(hashed, dict) or not isinstance(hashed.get("files"), dict):
        raise CIError("USAGE", "--files must be the output of 'lokstep-runtime hash'")
    body = {
        "algorithm": hashed.get("algorithm", "sha256"),
        "files": hashed["files"],
        "include": hashed.get("include", []),
        "exclude": hashed.get("exclude", []),
        "runtime_manifest_sha256": manifest_sha,
    }
    data = _json_object(
        _post(base, f"/api/v1/ci/builds/{args.build_id}/finalize/", header, body),
        "checksum_manifest",
        "checksum_manifest_sig",
    )
    digest = _write_signed(
        out, "checksums.json", data["checksum_manifest"], data["checksum_manifest_sig"]
    )
    expected = data.get("checksum_manifest_sha256")
    if expected is not None and expected != digest:
        raise CIError(
            "MANIFEST_SHA_MISMATCH",
            f"written checksums sha256 {digest} differs from the server's {_clean(expected)}",
        )
    if not args.no_verify:
        keyring = keyring_factory()
        runtime = load_runtime_manifest(out, keyring, args.app_id)
        load_checksum_manifest(out, keyring, runtime)
    return {"build_id": args.build_id, "checksum_manifest_sha256": digest}


def register(args, env: Mapping[str, str], keyring_factory) -> dict[str, str]:
    base = api_base(args.api, env)
    header = auth_header(args.oidc_token_file, env)
    body: dict[str, Any] = {
        "image_repository": args.image_repository,
        "image_digest": args.image_digest,
        "release_link": args.release_link,
    }
    if args.image_index_digest:
        body["image_index_digest"] = args.image_index_digest
    if args.release_notes_file:
        try:
            body["release_notes"] = Path(args.release_notes_file).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            raise CIError("USAGE", f"cannot read --release-notes-file: {_clean(error)}") from None
    if args.download_link:
        body["download_links"] = list(args.download_link)
    data = _json_object(
        _post(base, f"/api/v1/ci/builds/{args.build_id}/register/", header, body), "status"
    )
    return {"build_id": args.build_id, "status": str(data["status"])}


def abandon(args, env: Mapping[str, str], keyring_factory) -> dict[str, str]:
    base = api_base(args.api, env)
    header = auth_header(args.oidc_token_file, env)
    body = {"reason": args.reason} if args.reason else {}
    _post(
        base,
        f"/api/v1/ci/builds/{args.build_id}/abandon/",
        header,
        body,
        connect_retries=ABANDON_CONNECT_RETRIES,
    )
    return {"build_id": args.build_id, "status": "abandoned"}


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

    f = commands.add_parser("finalize", help="CI: sign the checksum manifest of the hashed tree")
    common(f)
    f.add_argument("--app-id", help="expected app ID (required unless --no-verify)")
    f.add_argument("--files", required=True, help="output of 'lokstep-runtime hash'")
    f.add_argument("--out", required=True, help="the directory 'prepare' wrote to")
    f.add_argument("--runtime-manifest-sha256", help="default: sha256 of OUT/runtime-manifest.json")
    f.add_argument("--no-verify", action="store_true", help="skip verifying the written files")

    r = commands.add_parser("register", help="CI: register the pushed image digests")
    common(r)
    r.add_argument("--image-repository", required=True)
    r.add_argument("--image-digest", required=True)
    r.add_argument("--image-index-digest")
    r.add_argument("--release-link", required=True)
    r.add_argument("--release-notes-file")
    r.add_argument("--download-link", action="append")

    a = commands.add_parser("abandon", help="CI: abandon a prepared or finalized build")
    common(a)
    a.add_argument("--reason")


HANDLERS = {"prepare": prepare, "finalize": finalize, "register": register, "abandon": abandon}


def run(args, keyring_factory) -> int:
    """Run a CI subcommand: key=value lines on stdout, exit 1 on any ``CIError``."""
    if args.command == "finalize" and not args.no_verify and not args.app_id:
        raise CIError("USAGE", "finalize needs --app-id (or --no-verify)")
    result = HANDLERS[args.command](args, os.environ, keyring_factory)
    for key, value in result.items():
        print(f"{key}={value}")
    return 0
