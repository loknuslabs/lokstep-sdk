import hashlib
import json

import httpx
import pytest
from helpers import (
    DEFAULT_APP_ID,
    DEFAULT_BUILD_ID,
    Root,
    checksum_signature,
    digest_statement,
    runtime_manifest,
)

from lokstep_runtime import ci, cli
from lokstep_runtime.manifest.canonical import canonicalize

API = "https://lokstep-api.test"
TOKEN = "eyJ.secret.token"
CI_KEY = "lkci_abc.secretvalue"


@pytest.fixture
def root():
    return Root()


@pytest.fixture(autouse=True)
def env(monkeypatch):
    for name in ("LOKSTEP_OIDC_TOKEN", "LOKSTEP_CI_KEY", "LOKSTEP_API_URL"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("LOKSTEP_OIDC_TOKEN", TOKEN)


@pytest.fixture
def server(monkeypatch, root):
    """Install a MockTransport; ``server.requests`` records calls, ``server.reply`` answers."""

    class Server:
        requests: list[httpx.Request] = []
        reply = None

    s = Server()
    s.requests = []

    def handler(request):
        s.requests.append(request)
        return s.reply(request)

    monkeypatch.setattr(ci, "HTTP_TRANSPORT", httpx.MockTransport(handler))
    monkeypatch.setattr(cli, "_keyring", lambda: root.keyring())
    return s


def prepare_reply(root, *, sha_override=None):
    runtime = runtime_manifest()
    body = canonicalize(runtime)
    key = root.certify(app_id=DEFAULT_APP_ID)
    return httpx.Response(
        201,
        json={
            "build_id": DEFAULT_BUILD_ID,
            "runtime_manifest": runtime,
            "runtime_manifest_sig": key.envelope(body),
            "runtime_manifest_sha256": sha_override or hashlib.sha256(body).hexdigest(),
        },
    ), key


def prepare_args(out, *extra):
    return [
        "prepare", "--api", API, "--app-id", DEFAULT_APP_ID, "--version", "1.2.0-beta.3",
        "--channel", "beta", "--distribution", "docker", "--platform", "linux",
        "--architecture", "amd64", "--component", "server", "--out", str(out), *extra,
    ]  # fmt: skip


def test_prepare_writes_canonical_files_and_prints_build_id(server, root, tmp_path, capsys):
    response, _ = prepare_reply(root)
    server.reply = lambda request: response
    assert cli.main(prepare_args(tmp_path / "m")) == 0
    out = capsys.readouterr().out.splitlines()
    assert f"build_id={DEFAULT_BUILD_ID}" in out
    written = (tmp_path / "m" / "runtime-manifest.json").read_bytes()
    assert written == canonicalize(runtime_manifest())
    assert f"runtime_manifest_sha256={hashlib.sha256(written).hexdigest()}" in out
    sig = json.loads((tmp_path / "m" / "runtime-manifest.json.sig").read_bytes())
    assert sig["alg"] == "Ed25519"
    request = server.requests[0]
    assert request.url.path == "/api/v1/ci/builds/prepare/"
    assert request.headers["authorization"] == f"GitHubOIDC {TOKEN}"
    assert json.loads(request.content)["app_id"] == DEFAULT_APP_ID
    assert TOKEN not in capsys.readouterr().err


def test_prepare_403_prints_the_error_code(server, tmp_path, capsys):
    server.reply = lambda request: httpx.Response(403, json={"error": "CI_NOT_ALLOWED_FOR_CHANNEL"})
    assert cli.main(prepare_args(tmp_path / "m")) == 1
    err = capsys.readouterr().err
    assert "lokstep-runtime: CI_NOT_ALLOWED_FOR_CHANNEL:" in err
    assert not (tmp_path / "m").exists()


def test_connection_error_exits_1_without_fallback(server, tmp_path, capsys):
    def boom(request):
        raise httpx.ConnectError("refused")

    server.reply = boom
    assert cli.main(prepare_args(tmp_path / "m")) == 1
    assert "CI_UNREACHABLE" in capsys.readouterr().err
    assert len(server.requests) == 1  # a POST is never retried
    assert not (tmp_path / "m").exists()


def test_timeout_exits_1(server, tmp_path, capsys):
    def slow(request):
        raise httpx.ReadTimeout("slow")

    server.reply = slow
    assert cli.main(prepare_args(tmp_path / "m")) == 1
    assert "CI_UNREACHABLE" in capsys.readouterr().err


def test_5xx_without_json_exits_1(server, tmp_path, capsys):
    server.reply = lambda request: httpx.Response(502, text="<html>bad gateway</html>")
    assert cli.main(prepare_args(tmp_path / "m")) == 1
    assert "HTTP_502" in capsys.readouterr().err


def test_sha_mismatch_fails(server, root, tmp_path, capsys):
    response, _ = prepare_reply(root, sha_override="0" * 64)
    server.reply = lambda request: response
    assert cli.main(prepare_args(tmp_path / "m")) == 1
    assert "MANIFEST_SHA_MISMATCH" in capsys.readouterr().err
    assert not (tmp_path / "m").exists()  # nothing is left in the build context


def test_stale_files_are_removed_before_a_failed_prepare(server, tmp_path):
    out = tmp_path / "m"
    out.mkdir()
    for name in ("runtime-manifest.json", "runtime-manifest.json.sig", "checksums.json"):
        (out / name).write_text("stale")
    server.reply = lambda request: httpx.Response(403, json={"error": "CI_AUTH_INVALID"})
    assert cli.main(prepare_args(out)) == 1
    assert list(out.iterdir()) == []


def test_verification_failure_is_a_hard_failure(server, root, tmp_path, monkeypatch, capsys):
    response, _ = prepare_reply(root)
    server.reply = lambda request: response
    monkeypatch.setattr(cli, "_keyring", lambda: Root().keyring())  # a different root
    assert cli.main(prepare_args(tmp_path / "m")) != 0
    assert not (tmp_path / "m").exists()
    (tmp_path / "n").mkdir()
    assert cli.main(prepare_args(tmp_path / "n")) != 0
    assert list((tmp_path / "n").iterdir()) == []  # no manifest, no signature, no stage dir
    assert cli.main(prepare_args(tmp_path / "m", "--no-verify")) == 0
    assert sorted(p.name for p in (tmp_path / "m").iterdir()) == [
        "runtime-manifest.json",
        "runtime-manifest.json.sig",
    ]


def test_prepare_rejects_a_malformed_build_id(server, root, tmp_path, capsys):
    response, _ = prepare_reply(root)
    body = json.loads(response.content)
    body["build_id"] = DEFAULT_BUILD_ID + "\nmalicious=1"
    server.reply = lambda request: httpx.Response(201, json=body)
    assert cli.main(prepare_args(tmp_path / "m")) == 1
    captured = capsys.readouterr()
    assert "CI_BAD_RESPONSE" in captured.err
    assert "malicious" not in captured.out
    assert not (tmp_path / "m").exists()


@pytest.mark.parametrize("command", ["finalize", "register", "abandon"])
@pytest.mark.parametrize(
    "bad", ["../x", "not-a-uuid", DEFAULT_BUILD_ID + "\n", "{" + DEFAULT_BUILD_ID + "}"]
)
def test_build_id_must_be_a_uuid(server, tmp_path, command, bad, capsys):
    argv = {
        "finalize": ["finalize", "--no-verify", "--files", "f", "--out", str(tmp_path)],
        "register": ["register", "--image-repository", "r", "--image-digest", "d",
                     "--release-link", "https://x.test"],
        "abandon": ["abandon"],
    }[command] + ["--api", API, "--build-id", bad]  # fmt: skip
    assert cli.main(argv) == 1
    assert server.requests == []
    assert "not a UUID" in capsys.readouterr().err


def test_ci_key_is_used_and_oidc_wins(server, root, tmp_path, monkeypatch):
    response, _ = prepare_reply(root)
    server.reply = lambda request: response
    monkeypatch.delenv("LOKSTEP_OIDC_TOKEN")
    monkeypatch.setenv("LOKSTEP_CI_KEY", CI_KEY)
    assert cli.main(prepare_args(tmp_path / "a")) == 0
    assert server.requests[-1].headers["authorization"] == f"Api-Key {CI_KEY}"
    monkeypatch.setenv("LOKSTEP_OIDC_TOKEN", TOKEN)
    assert cli.main(prepare_args(tmp_path / "b")) == 0
    assert server.requests[-1].headers["authorization"] == f"GitHubOIDC {TOKEN}"


def test_token_file(server, root, tmp_path, monkeypatch):
    response, _ = prepare_reply(root)
    server.reply = lambda request: response
    token_file = tmp_path / "tok"
    token_file.write_text("filetoken\n")
    assert cli.main(prepare_args(tmp_path / "m", "--oidc-token-file", str(token_file))) == 0
    assert server.requests[0].headers["authorization"] == "GitHubOIDC filetoken"


def test_no_credential_fails(server, tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("LOKSTEP_OIDC_TOKEN")
    assert cli.main(prepare_args(tmp_path / "m")) == 1
    assert "no credential" in capsys.readouterr().err
    assert server.requests == []


@pytest.mark.parametrize(
    "url",
    ["http://lokstep-api.test", "https://lokstep-api.test/api", "ftp://x", "https://u@x.test",
     "https://x.test?a=1"],
)  # fmt: skip
def test_bad_api_url_is_refused(server, tmp_path, url, capsys):
    argv = prepare_args(tmp_path / "m")
    argv[argv.index("--api") + 1] = url
    assert cli.main(argv) == 1
    assert server.requests == []


def test_http_localhost_and_env_api_url(server, root, tmp_path, monkeypatch):
    response, _ = prepare_reply(root)
    server.reply = lambda request: response
    monkeypatch.setenv("LOKSTEP_API_URL", "http://localhost:8000")
    argv = prepare_args(tmp_path / "m")
    i = argv.index("--api")
    del argv[i : i + 2]
    assert cli.main(argv) == 0
    assert str(server.requests[0].url) == "http://localhost:8000/api/v1/ci/builds/prepare/"


FILES = {"app/main.py": "a" * 64, "bin/python": "link:/usr/bin/python3"}


def hash_output(**overrides):
    """What ``lokstep-runtime hash`` prints (0.2: with ``root``)."""
    document = {
        "algorithm": "sha256",
        "root": "/app",
        "include": ["**/*"],
        "exclude": ["media/**"],
        "files": FILES,
    }
    document.update(overrides)
    return document


def finalize_args(tmp_path, out, *extra):
    return [
        "finalize", "--api", API, "--build-id", DEFAULT_BUILD_ID, "--app-id", DEFAULT_APP_ID,
        "--files", str(tmp_path / "files.json"), "--out", str(out), *extra,
    ]  # fmt: skip


def prepared(server, root, tmp_path, capsys, hashed=None):
    response, key = prepare_reply(root)
    server.reply = lambda request: response
    out = tmp_path / "m"
    assert cli.main(prepare_args(out)) == 0
    capsys.readouterr()
    (tmp_path / "files.json").write_bytes(canonicalize(hashed or hash_output()))
    return out, key


def signing_server(key, runtime_bytes, *, sha_override=None, sign_digest=None):
    """A finalize endpoint like LokSTEP's: it signs the statement for the digest it was sent."""

    def reply(request):
        body = json.loads(request.content)
        digest = sign_digest or body["checksum_manifest_sha256"]
        statement = {
            **digest_statement(DEFAULT_BUILD_ID, b"", runtime_bytes),
            "checksum_manifest_sha256": digest,
        }
        return httpx.Response(
            200,
            json={
                "checksum_manifest_sig": key.envelope(canonicalize(statement)),
                "checksum_manifest_sha256": sha_override or body["checksum_manifest_sha256"],
            },
        )

    return reply


def test_finalize_writes_checksums_and_sends_only_its_digest(server, root, tmp_path, capsys):
    out, key = prepared(server, root, tmp_path, capsys)
    runtime_bytes = (out / "runtime-manifest.json").read_bytes()
    server.reply = signing_server(key, runtime_bytes)
    assert cli.main(finalize_args(tmp_path, out)) == 0

    expected = {
        "schema_version": 2,
        "build_id": DEFAULT_BUILD_ID,
        "algorithm": "sha256",
        "root": "/app",
        "include": ["**/*"],
        "exclude": ["media/**"],
        "files": FILES,
    }
    written = (out / "checksums.json").read_bytes()
    assert written == canonicalize(expected)
    request = server.requests[-1]
    assert request.url.path == f"/api/v1/ci/builds/{DEFAULT_BUILD_ID}/finalize/"
    assert json.loads(request.content) == {
        "algorithm": "sha256",
        "checksum_manifest_sha256": hashlib.sha256(written).hexdigest(),
        "file_count": 2,
        "runtime_manifest_sha256": hashlib.sha256(runtime_bytes).hexdigest(),
    }
    # Ed25519 is deterministic: the envelope is exactly the one over the statement for these bytes.
    assert json.loads((out / "checksums.json.sig").read_bytes()) == checksum_signature(
        key, DEFAULT_BUILD_ID, written, runtime_bytes
    )
    printed = capsys.readouterr().out
    assert f"checksum_manifest_sha256={hashlib.sha256(written).hexdigest()}" in printed


def test_finalize_request_does_not_grow_with_the_tree(server, root, tmp_path, capsys):
    many = {f"site/pkg{i}/module.py": "b" * 64 for i in range(30_000)}
    out, key = prepared(server, root, tmp_path, capsys, hash_output(files=many))
    server.reply = signing_server(key, (out / "runtime-manifest.json").read_bytes())
    assert cli.main(finalize_args(tmp_path, out)) == 0
    assert len(server.requests[-1].content) < 512
    assert json.loads(server.requests[-1].content)["file_count"] == 30_000


def test_finalize_checksum_mismatch_fails(server, root, tmp_path, capsys):
    out, key = prepared(server, root, tmp_path, capsys)
    server.reply = signing_server(
        key, (out / "runtime-manifest.json").read_bytes(), sha_override="0" * 64
    )
    assert cli.main(finalize_args(tmp_path, out, "--no-verify")) == 1
    assert "MANIFEST_SHA_MISMATCH" in capsys.readouterr().err
    assert sorted(p.name for p in out.iterdir()) == [
        "runtime-manifest.json",
        "runtime-manifest.json.sig",
    ]


def test_finalize_refuses_a_signature_for_another_digest(server, root, tmp_path, capsys):
    out, key = prepared(server, root, tmp_path, capsys)
    server.reply = signing_server(
        key, (out / "runtime-manifest.json").read_bytes(), sign_digest="1" * 64
    )
    assert cli.main(finalize_args(tmp_path, out)) != 0
    assert "CHECKSUM_SIGNATURE_INVALID" in capsys.readouterr().err
    assert sorted(p.name for p in out.iterdir()) == [
        "runtime-manifest.json",
        "runtime-manifest.json.sig",
    ]


def test_finalize_verification_failure_leaves_no_checksums(
    server, root, tmp_path, capsys, monkeypatch
):
    out, key = prepared(server, root, tmp_path, capsys)
    (out / "checksums.json").write_text("stale from an earlier run")
    server.reply = signing_server(key, (out / "runtime-manifest.json").read_bytes())
    monkeypatch.setattr(cli, "_keyring", lambda: Root().keyring())  # a different root
    assert cli.main(finalize_args(tmp_path, out)) != 0
    assert sorted(p.name for p in out.iterdir()) == [
        "runtime-manifest.json",
        "runtime-manifest.json.sig",
    ]


@pytest.mark.parametrize(
    "hashed",
    [
        {k: v for k, v in hash_output().items() if k != "root"},  # a 0.1 hash output
        hash_output(root="app"),
        hash_output(algorithm="md5"),
        hash_output(files=["app/main.py"]),
        ["not", "an", "object"],
    ],
)
def test_finalize_refuses_bad_hash_output_before_calling_lokstep(
    server, root, tmp_path, capsys, hashed
):
    out, _ = prepared(server, root, tmp_path, capsys)
    (tmp_path / "files.json").write_bytes(canonicalize(hashed))
    calls = len(server.requests)
    assert cli.main(finalize_args(tmp_path, out)) == 1
    assert "USAGE" in capsys.readouterr().err
    assert len(server.requests) == calls


def test_finalize_needs_app_id_unless_no_verify(server, tmp_path, capsys):
    (tmp_path / "f.json").write_text("{}")
    argv = ["finalize", "--api", API, "--build-id", DEFAULT_BUILD_ID,
            "--files", str(tmp_path / "f.json"), "--out", str(tmp_path)]  # fmt: skip
    assert cli.main(argv) == 1
    assert "--app-id" in capsys.readouterr().err


def test_finalize_accepts_an_empty_file_list(server, root, tmp_path):
    """Desktop and mobile builds hash nothing: what finalize writes must still verify."""
    runtime = runtime_manifest(integrity_required=False)
    raw = canonicalize(runtime)
    key = root.certify(app_id=DEFAULT_APP_ID)
    out = tmp_path / "m"
    out.mkdir()
    (out / "runtime-manifest.json").write_bytes(raw)
    (out / "runtime-manifest.json.sig").write_bytes(canonicalize(key.envelope(raw)))
    (tmp_path / "files.json").write_text('{"algorithm":"sha256","root":"/","files":{}}')

    def reply(request):
        sent = json.loads(request.content)
        assert sent["file_count"] == 0
        statement = {
            "schema_version": 2,
            "type": "checksum_manifest_digest",
            "build_id": DEFAULT_BUILD_ID,
            "algorithm": "sha256",
            "checksum_manifest_sha256": sent["checksum_manifest_sha256"],
            "runtime_manifest_sha256": sent["runtime_manifest_sha256"],
        }
        return httpx.Response(200, json={
            "checksum_manifest_sig": key.envelope(canonicalize(statement)),
            "checksum_manifest_sha256": sent["checksum_manifest_sha256"],
        })  # fmt: skip

    server.reply = reply
    argv = ["finalize", "--api", API, "--build-id", DEFAULT_BUILD_ID, "--app-id", DEFAULT_APP_ID,
            "--files", str(tmp_path / "files.json"), "--out", str(out)]  # fmt: skip
    assert cli.main(argv) == 0
    assert json.loads((out / "checksums.json").read_text())["files"] == {}


def test_register_sends_digests(server, tmp_path, capsys):
    server.reply = lambda request: httpx.Response(
        200, json={"id": DEFAULT_BUILD_ID, "status": "registered"}
    )
    notes = tmp_path / "notes.md"
    notes.write_text("notes")
    digest = "sha256:" + "a" * 64
    argv = [
        "register", "--api", API, "--build-id", DEFAULT_BUILD_ID,
        "--image-repository", "ghcr.io/org/app", "--image-digest", digest,
        "--release-link", "https://github.com/org/app/releases/1",
        "--release-notes-file", str(notes),
    ]  # fmt: skip
    assert cli.main(argv) == 0
    body = json.loads(server.requests[0].content)
    assert body == {
        "image_repository": "ghcr.io/org/app",
        "image_digest": digest,
        "release_link": "https://github.com/org/app/releases/1",
        "release_notes": "notes",
    }
    assert "status=registered" in capsys.readouterr().out


def test_register_error_code(server, capsys):
    server.reply = lambda request: httpx.Response(409, json={"error": "DIGEST_ALREADY_REGISTERED"})
    argv = ["register", "--api", API, "--build-id", DEFAULT_BUILD_ID, "--image-repository", "r",
            "--image-digest", "d", "--release-link", "https://x.test/r"]  # fmt: skip
    assert cli.main(argv) == 1
    assert "DIGEST_ALREADY_REGISTERED" in capsys.readouterr().err


ARTIFACT = "sha256:" + "b" * 64
LINK = "https://downloads.example.com/app-1.2.0.dmg"


def register_argv(*extra):
    return ["register", "--api", API, "--build-id", DEFAULT_BUILD_ID,
            "--release-link", "https://x.test/r", *extra]  # fmt: skip


def test_register_artifact_body(server, capsys):
    server.reply = lambda request: httpx.Response(200, json={"status": "registered"})
    second = LINK.replace("dmg", "zip")
    argv = register_argv(
        "--artifact-sha256", ARTIFACT, "--download-link", LINK, "--download-link", second
    )
    assert cli.main(argv) == 0
    assert json.loads(server.requests[0].content) == {
        "artifact_sha256": ARTIFACT,
        "download_links": [LINK, second],
        "release_link": "https://x.test/r",
    }
    assert "status=registered" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("extra", "message"),
    [
        (["--image-repository", "ghcr.io/org/app"], "--image-repository"),
        (["--image-digest", "sha256:" + "a" * 64], "--image-digest"),
        (["--image-index-digest", "sha256:" + "a" * 64], "--image-index-digest"),
    ],
)
def test_register_rejects_artifact_with_image_flags(server, capsys, extra, message):
    argv = register_argv("--artifact-sha256", ARTIFACT, "--download-link", LINK, *extra)
    assert cli.main(argv) == 4
    assert message in capsys.readouterr().err
    assert server.requests == []


@pytest.mark.parametrize(
    "flags",
    [
        ["--artifact-sha256", ARTIFACT],  # no download link
        ["--artifact-sha256", "b" * 64, "--download-link", LINK],  # no sha256: prefix
        ["--artifact-sha256", ARTIFACT.upper(), "--download-link", LINK],
        ["--artifact-sha256", ARTIFACT, *["--download-link", LINK] * 51],
        ["--image-repository", "ghcr.io/org/app"],  # an image needs its digest too
        ["--image-digest", "sha256:" + "a" * 64],
        [],
    ],
)
def test_register_refuses_incomplete_targets(server, capsys, flags):
    assert cli.main(register_argv(*flags)) == 4
    assert "lokstep-runtime: USAGE:" in capsys.readouterr().err
    assert server.requests == []


def build_json_argv(tmp_path, **changes):
    values = {"api": API, "channel": "beta", "version": "1.2.0-beta.3", **changes}
    return ["write-build-json", "--api", values["api"], "--prepare-out", str(tmp_path / "m"),
            "--channel", values["channel"], "--version", values["version"],
            "--out", str(tmp_path / "client" / "public" / "build.json")]  # fmt: skip


@pytest.fixture
def prepared_dir(server, root, tmp_path, capsys):
    response, _ = prepare_reply(root)
    server.reply = lambda request: response
    assert cli.main(prepare_args(tmp_path / "m")) == 0
    capsys.readouterr()
    server.requests.clear()
    return tmp_path


def test_write_build_json_shape(prepared_dir, server, monkeypatch, capsys):
    monkeypatch.delenv("LOKSTEP_OIDC_TOKEN")  # it needs no credentials
    assert cli.main(build_json_argv(prepared_dir)) == 0
    written = json.loads((prepared_dir / "client" / "public" / "build.json").read_text())
    assert list(written) == ["schema", "app_id", "build_id", "api_url", "channel", "version"]
    assert written == {
        "schema": 1,
        "app_id": DEFAULT_APP_ID,
        "build_id": DEFAULT_BUILD_ID,
        "api_url": API,
        "channel": "beta",
        "version": "1.2.0-beta.3",
    }
    assert f"build_id={DEFAULT_BUILD_ID}" in capsys.readouterr().out
    assert server.requests == []


@pytest.mark.parametrize(
    "changes",
    [
        {"api": "https://api.example/path"},
        {"api": "http://api.example"},
        {"channel": "stable"},  # not what prepare was given
        {"version": "1.2.0"},
    ],
)
def test_write_build_json_refuses_bad_input(prepared_dir, capsys, changes):
    assert cli.main(build_json_argv(prepared_dir, **changes)) == 1
    assert "lokstep-runtime: USAGE:" in capsys.readouterr().err
    assert not (prepared_dir / "client").exists()


@pytest.mark.parametrize("content", [None, b"not json", b"[]", b'{"build": {}}'])
def test_write_build_json_needs_a_prepared_manifest(tmp_path, capsys, content):
    if content is not None:
        (tmp_path / "m").mkdir()
        (tmp_path / "m" / "runtime-manifest.json").write_bytes(content)
    assert cli.main(build_json_argv(tmp_path)) == 1
    assert "lokstep-runtime: USAGE:" in capsys.readouterr().err
    assert not (tmp_path / "client").exists()


def test_abandon_204(server, capsys):
    server.reply = lambda request: httpx.Response(204)
    argv = ["abandon", "--api", API, "--build-id", DEFAULT_BUILD_ID, "--reason", "build failed"]
    assert cli.main(argv) == 0
    assert json.loads(server.requests[0].content) == {"reason": "build failed"}
    assert server.requests[0].url.path.endswith("/abandon/")


def test_abandon_retries_connection_errors_only(server, capsys):
    calls = []

    def flaky(request):
        calls.append(1)
        if len(calls) < 3:
            raise httpx.ConnectError("refused")
        return httpx.Response(204)

    server.reply = flaky
    argv = ["abandon", "--api", API, "--build-id", DEFAULT_BUILD_ID]
    assert cli.main(argv) == 0
    assert len(calls) == 3
    calls.clear()
    server.reply = lambda request: (calls.append(1), httpx.Response(500, json={"error": "X"}))[1]
    assert cli.main(argv) == 1
    assert len(calls) == 1


def test_credentials_never_reach_output(server, tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("LOKSTEP_CI_KEY", CI_KEY)
    server.reply = lambda request: httpx.Response(401, json={"error": "CI_AUTH_INVALID"})
    assert cli.main(prepare_args(tmp_path / "m")) == 1
    captured = capsys.readouterr()
    assert TOKEN not in captured.out + captured.err
    assert CI_KEY not in captured.out + captured.err
