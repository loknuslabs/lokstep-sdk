import hashlib
import json
from datetime import timedelta

import pytest
from helpers import (
    DEFAULT_APP_ID,
    DEFAULT_BUILD_ID,
    DEFAULT_ISSUED_AT,
    Root,
    checksum_manifest,
    checksum_signature,
    digest_statement,
    runtime_manifest,
    write_manifests,
)

from lokstep_runtime import ErrorCode, ValidationFailure
from lokstep_runtime.manifest.canonical import canonicalize
from lokstep_runtime.manifest.keyring import load_keyring
from lokstep_runtime.manifest.loader import (
    DEFAULT_MANIFEST_DIR,
    ChecksumManifest,
    RuntimeManifest,
    checksum_digest_statement,
    load_checksum_manifest,
    load_runtime_manifest,
)

OTHER_APP_ID = "00000000-0000-4000-8000-000000000000"


@pytest.fixture
def root():
    return Root()


@pytest.fixture
def manifest_dir(tmp_path):
    return tmp_path / "lokstep"


def load(directory, keyring, expected_app_id=DEFAULT_APP_ID):
    return load_runtime_manifest(directory, keyring, expected_app_id)


def expect(code, directory, keyring, expected_app_id=DEFAULT_APP_ID):
    with pytest.raises(ValidationFailure) as info:
        load(directory, keyring, expected_app_id)
    assert info.value.code is code, info.value.detail
    return info.value


def resign(directory, written, raw: bytes):
    """Write ``raw`` as the manifest with a valid signature over exactly those bytes."""
    (directory / "runtime-manifest.json").write_bytes(raw)
    (directory / "runtime-manifest.json.sig").write_text(
        json.dumps(written.app_key.envelope(raw)), encoding="utf-8"
    )


# --- runtime manifest: success -------------------------------------------------------------


def test_default_dir():
    assert str(DEFAULT_MANIFEST_DIR) == "/app/lokstep"


def test_valid_manifest_loads(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    manifest = load(manifest_dir, root.keyring())

    assert isinstance(manifest, RuntimeManifest)
    assert manifest.schema_version == 1
    assert manifest.issued_at == DEFAULT_ISSUED_AT
    assert manifest.build.id == DEFAULT_BUILD_ID
    assert manifest.build.app_id == DEFAULT_APP_ID
    assert manifest.build.app_slug == "pennypusher"
    assert manifest.build.version == "1.2.0-beta.3"
    assert manifest.build.channel == "beta"
    assert manifest.build.distribution == "docker"
    assert manifest.build.platform == "linux"
    assert manifest.build.architecture == "amd64"
    assert manifest.build.component == "server"
    assert manifest.build.source.repository == "loknuslabs/pennypusher"
    assert manifest.build.source.sha == "a" * 40
    assert manifest.build.source.auth == "oidc"
    assert manifest.policy.node_revisions == (
        ("00000000-0000-0000-0000-000000000001", 4),
        ("00000000-0000-0000-0000-000000000002", 2),
    )
    assert manifest.policy.licensing.required is True
    assert manifest.policy.licensing.grace_hours == 72
    assert manifest.policy.integrity.required is True
    assert manifest.policy.integrity.algorithm == "sha256"
    assert manifest.policy.integrity.manifest == "checksums.json"
    assert manifest.policy.updates.enabled is True
    assert manifest.policy.updates.check_on_startup is True
    assert manifest.api.base_url == "https://lokstep-api.test"
    assert manifest.api.license_validation_path == "/api/v1/runtime/license/validate/"
    assert manifest.api.version_check_path == "/api/v1/runtime/versions/check/"
    assert manifest.raw == written.runtime_bytes
    assert manifest.sha256 == hashlib.sha256(written.runtime_bytes).hexdigest()
    assert manifest.kid == written.app_key.kid
    assert manifest.root == root.entry
    assert manifest.certificate == written.app_key.certificate


def test_accepts_str_path(manifest_dir, root):
    write_manifests(manifest_dir, root=root)
    assert load(str(manifest_dir), root.keyring()).build.id == DEFAULT_BUILD_ID


def test_sig_file_layout_does_not_matter(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    envelope = written.app_key.envelope(written.runtime_bytes)
    (manifest_dir / "runtime-manifest.json.sig").write_text(
        json.dumps(envelope, indent=4) + "\n", encoding="utf-8"
    )
    assert load(manifest_dir, root.keyring()).kid == written.app_key.kid


def test_issued_at_on_the_certificate_boundary_is_accepted(manifest_dir, root):
    key = root.certify(not_before=DEFAULT_ISSUED_AT, not_after=DEFAULT_ISSUED_AT)
    write_manifests(manifest_dir, root=root, app_key=key)
    assert load(manifest_dir, root.keyring()).issued_at == DEFAULT_ISSUED_AT


def test_base_url_origin_is_normalized(manifest_dir, root):
    write_manifests(
        manifest_dir,
        root=root,
        runtime=runtime_manifest(base_url="https://LOKSTEP-API.test:443/"),
    )
    api = load(manifest_dir, root.keyring()).api
    assert api.base_url == "https://LOKSTEP-API.test:443/"
    assert api.origin == "https://lokstep-api.test"


# --- runtime manifest: the brief's refusal cases ------------------------------------------


def test_tampered_byte_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    tampered = written.runtime_bytes.replace(
        b'"version":"1.2.0-beta.3"', b'"version":"1.2.0-beta.4"'
    )
    assert tampered != written.runtime_bytes
    (manifest_dir / "runtime-manifest.json").write_bytes(tampered)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_policy_tamper_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    tampered = written.runtime_bytes.replace(b'"required":true', b'"required":false', 1)
    assert tampered != written.runtime_bytes
    (manifest_dir / "runtime-manifest.json").write_bytes(tampered)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


@pytest.mark.parametrize("index", [0, 1, 17, -2, -1])
def test_any_flipped_byte_is_refused(manifest_dir, root, index):
    written = write_manifests(manifest_dir, root=root)
    raw = bytearray(written.runtime_bytes)
    raw[index] ^= 0x01
    (manifest_dir / "runtime-manifest.json").write_bytes(bytes(raw))
    with pytest.raises(ValidationFailure) as info:
        load(manifest_dir, root.keyring())
    assert info.value.code in {
        ErrorCode.MANIFEST_SIGNATURE_INVALID,
        ErrorCode.UNSUPPORTED_MANIFEST_VERSION,
    }


def test_certificate_for_another_app_is_refused(manifest_dir, root):
    key = root.certify(app_id=OTHER_APP_ID)
    write_manifests(manifest_dir, root=root, app_key=key)
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, manifest_dir, root.keyring())


def test_issued_at_after_not_after_is_refused(manifest_dir, root):
    key = root.certify(not_after=DEFAULT_ISSUED_AT - timedelta(seconds=1))
    write_manifests(manifest_dir, root=root, app_key=key)
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, manifest_dir, root.keyring())


def test_issued_at_before_not_before_is_refused(manifest_dir, root):
    key = root.certify(not_before=DEFAULT_ISSUED_AT + timedelta(seconds=1))
    write_manifests(manifest_dir, root=root, app_key=key)
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, manifest_dir, root.keyring())


def test_unknown_root_kid_is_refused(manifest_dir, root):
    write_manifests(manifest_dir, root=root)
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, manifest_dir, Root(kid="root-other").keyring())


def test_production_keyring_refuses_a_test_root(manifest_dir, root):
    write_manifests(manifest_dir, root=root)
    expect(
        ErrorCode.KEY_CERTIFICATE_INVALID, manifest_dir, load_keyring(None, allow_override=False)
    )


def test_schema_2_is_refused(manifest_dir, root):
    document = runtime_manifest()
    document["schema_version"] = 2
    write_manifests(manifest_dir, root=root, runtime=document)
    expect(ErrorCode.UNSUPPORTED_MANIFEST_VERSION, manifest_dir, root.keyring())


@pytest.mark.parametrize("value", ["1", True, None, 0])
def test_schema_version_must_be_the_integer_1(manifest_dir, root, value):
    document = runtime_manifest()
    document["schema_version"] = value
    write_manifests(manifest_dir, root=root, runtime=document)
    expect(ErrorCode.UNSUPPORTED_MANIFEST_VERSION, manifest_dir, root.keyring())


def test_missing_schema_version_is_refused(manifest_dir, root):
    document = runtime_manifest()
    del document["schema_version"]
    write_manifests(manifest_dir, root=root, runtime=document)
    expect(ErrorCode.UNSUPPORTED_MANIFEST_VERSION, manifest_dir, root.keyring())


@pytest.mark.parametrize("name", ["runtime-manifest.json", "runtime-manifest.json.sig"])
def test_missing_file_is_refused(manifest_dir, root, name):
    write_manifests(manifest_dir, root=root)
    (manifest_dir / name).unlink()
    error = expect(ErrorCode.MANIFEST_NOT_FOUND, manifest_dir, root.keyring())
    assert name in error.detail


def test_missing_directory_is_refused(tmp_path, root):
    expect(ErrorCode.MANIFEST_NOT_FOUND, tmp_path / "nowhere", root.keyring())


def test_manifest_that_is_a_directory_is_refused(manifest_dir, root):
    (manifest_dir / "runtime-manifest.json").mkdir(parents=True)
    expect(ErrorCode.MANIFEST_NOT_FOUND, manifest_dir, root.keyring())


def test_staging_root_needs_the_override(manifest_dir, tmp_path):
    staging = Root(kid="root-staging", environment="staging")
    write_manifests(manifest_dir, root=staging)
    path = tmp_path / "keyring.json"
    path.write_text(json.dumps(staging.keyring_json()), encoding="utf-8")

    expect(ErrorCode.KEY_CERTIFICATE_INVALID, manifest_dir, load_keyring(str(path), False))
    manifest = load(manifest_dir, load_keyring(str(path), True))
    assert manifest.root.environment == "staging"


@pytest.mark.parametrize(
    "base_url",
    [
        "https://evil.test",
        "https://lokstep-api.test.evil.test",
        "http://lokstep-api.test",
        "https://lokstep-api.test:8443",
    ],
)
def test_base_url_not_bound_to_the_root_is_refused(manifest_dir, root, base_url):
    write_manifests(manifest_dir, root=root, runtime=runtime_manifest(base_url=base_url))
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


@pytest.mark.parametrize(
    "base_url",
    ["lokstep-api.test", "https://user@lokstep-api.test", "https://lokstep-api.test?x=1", ""],
)
def test_malformed_base_url_is_refused(manifest_dir, root, base_url):
    write_manifests(manifest_dir, root=root, runtime=runtime_manifest(base_url=base_url))
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_base_url_bound_to_another_root_is_refused(manifest_dir, root):
    # Signed by the staging root, which only allows the staging API, but pointing at production.
    staging = Root(kid="root-staging", api_origins=("https://staging.lokstep.test",))
    write_manifests(manifest_dir, root=staging)  # base_url https://lokstep-api.test
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, Root().keyring(staging))


def test_app_id_different_from_lokstep_toml_is_refused(manifest_dir, root):
    write_manifests(manifest_dir, root=root)
    error = expect(ErrorCode.BUILD_IDENTITY_INVALID, manifest_dir, root.keyring(), OTHER_APP_ID)
    assert DEFAULT_APP_ID in error.detail and OTHER_APP_ID in error.detail


def test_manifest_and_certificate_disagree_on_the_app(manifest_dir, root):
    # The manifest claims another app than the key that signed it is certified for.
    key = root.certify(app_id=DEFAULT_APP_ID)
    write_manifests(
        manifest_dir, root=root, app_key=key, runtime=runtime_manifest(app_id=OTHER_APP_ID)
    )
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, manifest_dir, root.keyring(), OTHER_APP_ID)


# --- runtime manifest: exact bytes and strict JSON ----------------------------------------


def test_non_canonical_bytes_are_refused_even_when_signed(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    resign(manifest_dir, written, json.dumps(written.runtime, indent=2).encode())
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_trailing_newline_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    resign(manifest_dir, written, written.runtime_bytes + b"\n")
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_duplicate_keys_are_refused_even_when_signed(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    raw = b'{"schema_version":1,' + written.runtime_bytes[1:]
    resign(manifest_dir, written, raw)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_floats_are_refused_even_when_signed(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    raw = written.runtime_bytes.replace(b'"grace_hours":72', b'"grace_hours":72.0')
    resign(manifest_dir, written, raw)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_unsafe_integers_are_refused_even_when_signed(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    raw = written.runtime_bytes.replace(b'"grace_hours":72', b'"grace_hours":9007199254740992')
    resign(manifest_dir, written, raw)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


@pytest.mark.parametrize("raw", [b"", b"not json", b"[]", b"\xff\xfe"])
def test_garbage_manifest_is_refused(manifest_dir, root, raw):
    written = write_manifests(manifest_dir, root=root)
    resign(manifest_dir, written, raw)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


@pytest.mark.parametrize("raw", [b"", b"not json", b"[]", b'{"a":1,"a":1}', b'{"x":1.5}'])
def test_garbage_signature_file_is_refused(manifest_dir, root, raw):
    write_manifests(manifest_dir, root=root)
    (manifest_dir / "runtime-manifest.json.sig").write_bytes(raw)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


def _drop(document, dotted):
    *parents, leaf = dotted.split(".")
    target = document
    for part in parents:
        target = target[part]
    del target[leaf]


def _set(document, dotted, value):
    *parents, leaf = dotted.split(".")
    target = document
    for part in parents:
        target = target[part]
    target[leaf] = value


REQUIRED_PATHS = [
    "issued_at",
    "build",
    "build.id",
    "build.app_id",
    "build.app_slug",
    "build.version",
    "build.channel",
    "build.distribution",
    "build.platform",
    "build.architecture",
    "build.component",
    "build.source",
    "build.source.repository",
    "build.source.sha",
    "build.source.auth",
    "policy",
    "policy.node_revisions",
    "policy.licensing",
    "policy.licensing.required",
    "policy.licensing.grace_hours",
    "policy.integrity",
    "policy.integrity.required",
    "policy.integrity.algorithm",
    "policy.integrity.manifest",
    "policy.updates",
    "policy.updates.enabled",
    "policy.updates.check_on_startup",
    "api",
    "api.base_url",
    "api.license_validation_path",
    "api.version_check_path",
]


@pytest.mark.parametrize("path", REQUIRED_PATHS)
def test_every_field_is_required(manifest_dir, root, path):
    document = runtime_manifest()
    _drop(document, path)
    write_manifests(manifest_dir, root=root, runtime=document)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


@pytest.mark.parametrize(
    "path, value",
    [
        ("issued_at", "2026-12-21T10:00:00+00:00"),
        ("issued_at", 1798020000),
        ("build.id", 7),
        ("build.app_id", None),
        ("build.source", "loknuslabs/pennypusher"),
        ("build.source.sha", None),
        ("policy.node_revisions", {"a": 1}),
        ("policy.node_revisions", [["node", "4"]]),
        ("policy.node_revisions", [["node", True]]),
        ("policy.node_revisions", [["node"]]),
        ("policy.node_revisions", [[4, "node"]]),
        ("policy.licensing.required", 1),
        ("policy.licensing.required", "true"),
        ("policy.licensing.grace_hours", "72"),
        ("policy.licensing.grace_hours", True),
        ("policy.licensing.grace_hours", -1),
        ("policy.integrity.required", None),
        ("policy.integrity.algorithm", 256),
        ("policy.updates.enabled", 0),
        ("policy.updates.check_on_startup", "yes"),
        ("api.base_url", None),
        ("api.license_validation_path", "api/v1/runtime/license/validate/"),
        ("api.version_check_path", 3),
        ("policy", []),
    ],
)
def test_field_types_are_validated(manifest_dir, root, path, value):
    document = runtime_manifest()
    _set(document, path, value)
    write_manifests(manifest_dir, root=root, runtime=document)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_unknown_fields_are_tolerated_when_signed(manifest_dir, root):
    document = runtime_manifest()
    document["build"]["extra"] = "x"
    document["future"] = {"a": [1]}
    write_manifests(manifest_dir, root=root, runtime=document)
    assert load(manifest_dir, root.keyring()).build.id == DEFAULT_BUILD_ID


def test_empty_node_revisions_and_zero_grace(manifest_dir, root):
    document = runtime_manifest(grace_hours=0, licensing_required=False)
    document["policy"]["node_revisions"] = []
    write_manifests(manifest_dir, root=root, runtime=document)
    manifest = load(manifest_dir, root.keyring())
    assert manifest.policy.node_revisions == ()
    assert manifest.policy.licensing.grace_hours == 0
    assert manifest.policy.licensing.required is False


# --- checksum manifest --------------------------------------------------------------------


def load_both(directory, keyring):
    runtime = load(directory, keyring)
    return runtime, load_checksum_manifest(directory, keyring, runtime)


def expect_checksums(code, directory, keyring):
    runtime = load(directory, keyring)
    with pytest.raises(ValidationFailure) as info:
        load_checksum_manifest(directory, keyring, runtime)
    assert info.value.code is code, info.value.detail
    return info.value


def resign_checksums(directory, written, raw: bytes):
    """Write ``raw`` as checksums.json with a valid signature over its digest statement."""
    (directory / "checksums.json").write_bytes(raw)
    signature = checksum_signature(written.app_key, DEFAULT_BUILD_ID, raw, written.runtime_bytes)
    (directory / "checksums.json.sig").write_text(json.dumps(signature), encoding="utf-8")


def test_valid_checksum_manifest_loads(manifest_dir, root):
    files = {
        "app/main.py": "0" * 64,
        "bin/python": "link:/usr/bin/python3",
        "lokstep.toml": "f" * 64,
    }
    written = write_manifests(manifest_dir, root=root, checksums=checksum_manifest(files=files))
    _, checksums = load_both(manifest_dir, root.keyring())
    assert isinstance(checksums, ChecksumManifest)
    assert checksums.schema_version == 2
    assert checksums.build_id == DEFAULT_BUILD_ID
    assert checksums.algorithm == "sha256"
    assert checksums.root == "/app"
    assert checksums.include == ("**/*",)
    assert checksums.exclude == ("media/**",)
    assert dict(checksums.files) == files
    assert checksums.raw == written.checksums_bytes
    assert checksums.sha256 == hashlib.sha256(written.checksums_bytes).hexdigest()
    assert checksums.kid == written.app_key.kid


def test_checksum_files_mapping_is_read_only(manifest_dir, root):
    write_manifests(manifest_dir, root=root)
    _, checksums = load_both(manifest_dir, root.keyring())
    with pytest.raises(TypeError):
        checksums.files["x"] = "0" * 64


def test_tampered_checksum_manifest_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    good = written.checksums["files"]["app/main.py"]
    (manifest_dir / "checksums.json").write_bytes(
        written.checksums_bytes.replace(good.encode(), b"0" * 64)
    )
    expect_checksums(ErrorCode.CHECKSUM_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_checksum_signed_by_another_app_key_is_refused(manifest_dir, root):
    # A second valid key of the same app: still refused, the build's key signs both documents.
    written = write_manifests(manifest_dir, root=root)
    other = root.certify()
    (manifest_dir / "checksums.json.sig").write_text(
        json.dumps(other.envelope(written.checksums_bytes)), encoding="utf-8"
    )
    expect_checksums(ErrorCode.CHECKSUM_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_checksum_signed_by_a_key_of_another_app_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    other = root.certify(app_id=OTHER_APP_ID, kid=written.app_key.kid)
    (manifest_dir / "checksums.json.sig").write_text(
        json.dumps(other.envelope(written.checksums_bytes)), encoding="utf-8"
    )
    expect_checksums(ErrorCode.CHECKSUM_SIGNATURE_INVALID, manifest_dir, root.keyring())


@pytest.mark.parametrize("name", ["checksums.json", "checksums.json.sig"])
def test_missing_checksum_file_is_refused(manifest_dir, root, name):
    write_manifests(manifest_dir, root=root)
    (manifest_dir / name).unlink()
    error = expect_checksums(ErrorCode.CHECKSUM_MANIFEST_INVALID, manifest_dir, root.keyring())
    assert name in error.detail


def test_non_canonical_checksum_manifest_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    resign_checksums(manifest_dir, written, json.dumps(written.checksums, indent=1).encode())
    expect_checksums(ErrorCode.CHECKSUM_MANIFEST_INVALID, manifest_dir, root.keyring())


def test_duplicate_keys_in_checksum_manifest_are_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    raw = written.checksums_bytes.replace(
        b'"files":{', b'"files":{"app/main.py":"' + b"0" * 64 + b'",', 1
    )
    resign_checksums(manifest_dir, written, raw)
    expect_checksums(ErrorCode.CHECKSUM_MANIFEST_INVALID, manifest_dir, root.keyring())


def test_checksum_manifest_for_another_build_is_refused(manifest_dir, root):
    write_manifests(
        manifest_dir,
        root=root,
        checksums=checksum_manifest(build_id="11111111-1111-4111-8111-111111111111"),
    )
    expect_checksums(ErrorCode.CHECKSUM_MANIFEST_INVALID, manifest_dir, root.keyring())


@pytest.mark.parametrize("version", [1, 3, "2", True])
def test_checksum_schema_other_than_2_is_refused(manifest_dir, root, version):
    document = checksum_manifest()
    document["schema_version"] = version
    write_manifests(manifest_dir, root=root, checksums=document)
    expect_checksums(ErrorCode.UNSUPPORTED_MANIFEST_VERSION, manifest_dir, root.keyring())


def test_checksum_signature_covers_the_digest_statement(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    envelope = json.loads((manifest_dir / "checksums.json.sig").read_bytes())
    statement = digest_statement(DEFAULT_BUILD_ID, written.checksums_bytes, written.runtime_bytes)
    assert envelope == written.app_key.envelope(canonicalize(statement))
    assert (
        checksum_digest_statement(
            build_id=DEFAULT_BUILD_ID,
            checksum_manifest_sha256=statement["checksum_manifest_sha256"],
            runtime_manifest_sha256=statement["runtime_manifest_sha256"],
        )
        == statement
    )
    load_both(manifest_dir, root.keyring())


def test_checksum_statement_for_another_runtime_manifest_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    other_runtime = canonicalize({**written.runtime, "issued_at": "2026-12-21T10:00:01Z"})
    signature = checksum_signature(
        written.app_key, DEFAULT_BUILD_ID, written.checksums_bytes, other_runtime
    )
    (manifest_dir / "checksums.json.sig").write_text(json.dumps(signature), encoding="utf-8")
    expect_checksums(ErrorCode.CHECKSUM_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_checksum_statement_for_another_build_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    signature = checksum_signature(
        written.app_key,
        "11111111-1111-4111-8111-111111111111",
        written.checksums_bytes,
        written.runtime_bytes,
    )
    (manifest_dir / "checksums.json.sig").write_text(json.dumps(signature), encoding="utf-8")
    expect_checksums(ErrorCode.CHECKSUM_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_signature_over_the_file_bytes_is_refused(manifest_dir, root):
    """The 0.1 envelope (over checksums.json itself) no longer verifies."""
    written = write_manifests(manifest_dir, root=root)
    (manifest_dir / "checksums.json.sig").write_text(
        json.dumps(written.app_key.envelope(written.checksums_bytes)), encoding="utf-8"
    )
    expect_checksums(ErrorCode.CHECKSUM_SIGNATURE_INVALID, manifest_dir, root.keyring())


@pytest.mark.parametrize(
    "field, value",
    [
        ("algorithm", "md5"),
        ("root", 5),
        ("root", "app"),
        ("include", "**/*"),
        ("include", [1]),
        ("exclude", None),
        ("files", []),
        ("files", {"app/main.py": "A" * 64}),
        ("files", {"app/main.py": "0" * 63}),
        ("files", {"app/main.py": 5}),
        ("files", {"app/main.py": "link:"}),
        ("files", {"/etc/passwd": "0" * 64}),
        ("files", {"../outside.py": "0" * 64}),
        ("files", {"app/../../outside.py": "0" * 64}),
        ("files", {"": "0" * 64}),
        ("files", {"app\\main.py": "0" * 64}),
        ("build_id", None),
    ],
)
def test_checksum_field_types_are_validated(manifest_dir, root, field, value):
    document = checksum_manifest()
    document[field] = value
    write_manifests(manifest_dir, root=root, checksums=document)
    expect_checksums(ErrorCode.CHECKSUM_MANIFEST_INVALID, manifest_dir, root.keyring())


@pytest.mark.parametrize("field", ["build_id", "algorithm", "root", "include", "exclude", "files"])
def test_every_checksum_field_is_required(manifest_dir, root, field):
    document = checksum_manifest()
    del document[field]
    write_manifests(manifest_dir, root=root, checksums=document)
    expect_checksums(ErrorCode.CHECKSUM_MANIFEST_INVALID, manifest_dir, root.keyring())


def test_checksum_manifest_canonical_bytes_hash(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    _, checksums = load_both(manifest_dir, root.keyring())
    assert canonicalize(written.checksums) == checksums.raw


def test_deeply_nested_manifest_is_refused_without_a_traceback(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    resign(manifest_dir, written, b'{"a":' + b"[" * 100000 + b"]" * 100000 + b"}")
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


# --- fix round 1: lone surrogates, base_url shape -----------------------------------------


def _encodable(failure):
    str(failure).encode("utf-8")


def test_surrogate_in_manifest_field_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    raw = written.runtime_bytes.replace(b'"app_slug":"pennypusher"', b'"app_slug":"\\ud800"')
    assert raw != written.runtime_bytes
    resign(manifest_dir, written, raw)
    _encodable(expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring()))


def test_surrogate_in_manifest_key_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    raw = written.runtime_bytes.replace(b'"app_slug"', b'"\\udc00app_slug"')
    resign(manifest_dir, written, raw)
    _encodable(expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring()))


@pytest.mark.parametrize(
    "replace",
    [
        (b'"alg":"Ed25519","app_id"', b'"alg":"Ed25519","\\ud800":1,"app_id"'),
        (b'"root_kid":"root-test-1"', b'"root_kid":"root-\\ud800"'),
    ],
)
def test_surrogate_in_signature_file_certificate_is_refused(manifest_dir, root, replace):
    write_manifests(manifest_dir, root=root)
    sig_path = manifest_dir / "runtime-manifest.json.sig"
    envelope = json.loads(sig_path.read_text("utf-8"))
    raw = json.dumps(envelope, separators=(",", ":"), sort_keys=True).encode()
    old, new = replace
    assert old in raw, raw
    sig_path.write_bytes(raw.replace(old, new))
    # The .sig file fails strict parsing before its certificate is looked at.
    _encodable(expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring()))


def test_surrogate_in_checksum_path_is_refused(manifest_dir, root):
    written = write_manifests(manifest_dir, root=root)
    raw = written.checksums_bytes.replace(b'"app/main.py"', b'"app/\\ud800.py"')
    resign_checksums(manifest_dir, written, raw)
    runtime = load(manifest_dir, root.keyring())
    with pytest.raises(ValidationFailure) as info:
        load_checksum_manifest(manifest_dir, root.keyring(), runtime)
    assert info.value.code is ErrorCode.CHECKSUM_MANIFEST_INVALID
    _encodable(info.value)


def test_api_exposes_the_verified_origin_and_urls(manifest_dir, root):
    write_manifests(manifest_dir, root=root)
    api = load(manifest_dir, root.keyring()).api
    assert api.origin == "https://lokstep-api.test"
    assert api.license_validation_url == (
        "https://lokstep-api.test/api/v1/runtime/license/validate/"
    )
    assert api.version_check_url == "https://lokstep-api.test/api/v1/runtime/versions/check/"


@pytest.mark.parametrize("base_url", ["https://lokstep-api.test/", "HTTPS://Lokstep-API.test:443"])
def test_base_url_without_path_is_accepted(manifest_dir, root, base_url):
    write_manifests(manifest_dir, root=root, runtime=runtime_manifest(base_url=base_url))
    api = load(manifest_dir, root.keyring()).api
    assert api.base_url == base_url
    assert api.origin == "https://lokstep-api.test"


@pytest.mark.parametrize(
    "base_url",
    [
        "https://lokstep-api.test/api",
        "https://lokstep-api.test/api/",
        "https://lokstep-api.test//",
        "https://lokstep-api.test/?",
        "https://lokstep-api.test/#",
        "https://lokstep-api.test?x=1",
        "https://lokstep-api.test#frag",
        "https://u:p@lokstep-api.test",
        "https://lokstep-api.test:8443\\@evil.test",
        " https://lokstep-api.test",
    ],
)
def test_base_url_with_path_query_fragment_or_userinfo_is_refused(manifest_dir, root, base_url):
    write_manifests(manifest_dir, root=root, runtime=runtime_manifest(base_url=base_url))
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


@pytest.mark.parametrize(
    "path",
    ["//evil.test/x", "/a?b", "/a#b", "/a b", "/a\\b", "/a\n"],
)
def test_api_paths_must_be_plain_absolute_paths(manifest_dir, root, path):
    document = runtime_manifest()
    document["api"]["license_validation_path"] = path
    write_manifests(manifest_dir, root=root, runtime=document)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, manifest_dir, root.keyring())


def test_app_id_mismatch_detail_quotes_values(manifest_dir, root):
    write_manifests(manifest_dir, root=root)
    error = expect(ErrorCode.BUILD_IDENTITY_INVALID, manifest_dir, root.keyring(), "toml-\ud800")
    _encodable(error)
