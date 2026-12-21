"""Integrity config, hasher, verifier and the ``hash`` / ``verify`` CLI (Task 14)."""

from __future__ import annotations

import hashlib
import json
import os
import re
import time
from pathlib import Path

import pytest
from helpers import DEFAULT_APP_ID, Root, checksum_manifest, runtime_manifest, write_manifests

from lokstep_runtime.cli import main
from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.integrity import (
    HashError,
    IntegrityConfig,
    build_checksum_document,
    effective_globs,
    hash_tree,
    load_config,
    verify_integrity,
    verify_tree,
)
from lokstep_runtime.integrity._walk import glob_to_regex
from lokstep_runtime.manifest import canonicalize, load_checksum_manifest, load_runtime_manifest

SHA = hashlib.sha256


def make_config(root: Path, **overrides) -> IntegrityConfig:
    values = {
        "app_id": DEFAULT_APP_ID,
        "root": root,
        "protect_site_packages": False,
        "purelib": root.parent / "no-such-purelib",
        "include": ["**/*"],
        "exclude": ["media/**", "**/*.pyc", "lokstep/checksums.json"],
    }
    values.update(overrides)
    return IntegrityConfig(**values)


def signed(config: IntegrityConfig) -> dict:
    """What CI would sign: the real hasher output."""
    return build_checksum_document(config)


def code_of(config: IntegrityConfig, manifest: dict) -> ErrorCode:
    with pytest.raises(ValidationFailure) as info:
        verify_tree(config, manifest)
    return info.value.code


@pytest.fixture
def tree(tmp_path: Path) -> IntegrityConfig:
    root = tmp_path / "app"
    (root / "core").mkdir(parents=True)
    (root / "core/views.py").write_text("print('views')\n")
    (root / "main.py").write_text("print('hi')\n")
    (root / "media").mkdir()
    (root / "lokstep").mkdir()
    return make_config(root)


# --- config ---------------------------------------------------------------------------------


def write_toml(path: Path, body: str) -> Path:
    path.write_text(body)
    return path


def test_load_config_defaults(tmp_path: Path):
    config = load_config(
        write_toml(tmp_path / "l.toml", f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\n')
    )
    assert config.app_id == DEFAULT_APP_ID
    assert config.root == Path("/app")
    assert config.include == ["**/*"]
    assert "media/**" in config.exclude and ".env*" in config.exclude
    assert "lokstep/runtime-manifest.json.sig" in config.exclude
    assert config.protect_site_packages is True


def test_load_config_values(tmp_path: Path):
    toml = (
        f'[lokstep]\napp_id = "{DEFAULT_APP_ID.upper()}"\nroot = "/srv"\n'
        '[integrity]\ninclude = ["src/**"]\nexclude = ["src/x"]\nprotect_site_packages = false\n'
    )
    config = load_config(write_toml(tmp_path / "l.toml", toml))
    assert config.app_id == DEFAULT_APP_ID
    assert config.root == Path("/srv")
    assert config.include == ["src/**"]
    assert config.exclude[0] == "src/x" and "lokstep/checksums.json" in config.exclude
    assert config.protect_site_packages is False


@pytest.mark.parametrize(
    "body",
    [
        "",
        '[lokstep]\napp_id = "nope"\n',
        "[lokstep]\napp_id = 5\n",
        "[lokstep\n",
        f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\nroot = "relative"\n',
        f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\n[integrity]\ninclude = "x"\n',
        f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\n[integrity]\nprotect_site_packages = "yes"\n',
    ],
)
def test_load_config_rejects_bad_files(tmp_path: Path, body: str):
    with pytest.raises(ValidationFailure) as info:
        load_config(write_toml(tmp_path / "l.toml", body))
    assert info.value.code is ErrorCode.BUILD_IDENTITY_INVALID


def test_load_config_missing_file(tmp_path: Path):
    with pytest.raises(ValidationFailure) as info:
        load_config(tmp_path / "absent.toml")
    assert info.value.code is ErrorCode.BUILD_IDENTITY_INVALID


# --- globs ----------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("glob", "path", "expected"),
    [
        ("**/*", "a", True),
        ("**/*", "a/b/c.py", True),
        ("*.pyc", "x.pyc", True),
        ("*.pyc", "a/x.pyc", False),
        ("**/*.pyc", "x.pyc", True),
        ("**/*.pyc", "a/b/x.pyc", True),
        ("**/*.pyc", "x.pyc.txt", False),
        ("media/**", "media/x.png", True),
        ("media/**", "media/a/b/x.png", True),
        ("media/**", "mediax/x.png", False),
        ("media/**", "other/media/x.png", False),
        ("**/__pycache__/**", "__pycache__/m.pyc", True),
        ("**/__pycache__/**", "a/b/__pycache__/m.pyc", True),
        ("**/__pycache__/**", "a/__pycache__x/m.pyc", False),
        ("a/**/b", "a/b", True),
        ("a/**/b", "a/x/y/b", True),
        ("a/**/b", "ab", False),
        (".env*", ".env", True),
        (".env*", ".env.local", True),
        (".env*", "sub/.env", False),
        ("a/*/c", "a/b/c", True),
        ("a/*/c", "a/b/x/c", False),
        ("a/*", "a/b/c", False),
        ("f?.py", "f1.py", True),
        ("f?.py", "f/.py", False),
        ("[ab].txt", "a.txt", True),
        ("[ab].txt", "c.txt", False),
        ("[!ab].txt", "c.txt", True),
        ("a.b", "aXb", False),
        ("lokstep/checksums.json", "lokstep/checksums.json", True),
        ("lokstep/checksums.json", "lokstep/checksums.json.sig", False),
        ("a**b", "axxb", True),
        ("a**b", "a/b", False),
    ],
)
def test_glob_semantics(glob: str, path: str, expected: bool):
    assert bool(re.fullmatch(glob_to_regex(glob), path, re.DOTALL)) is expected


# --- hasher / verifier ----------------------------------------------------------------------


def test_hash_tree_keys_and_digests(tree: IntegrityConfig):
    (tree.root / "media/x.png").write_bytes(b"x")  # excluded
    files = hash_tree(tree)
    assert files == {
        "core/views.py": SHA(b"print('views')\n").hexdigest(),
        "main.py": SHA(b"print('hi')\n").hexdigest(),
    }
    assert list(files) == sorted(files)
    assert all(re.fullmatch(r"[0-9a-f]{64}", value) for value in files.values())


def test_hash_is_deterministic(tree: IntegrityConfig):
    assert canonicalize(build_checksum_document(tree)) == canonicalize(
        build_checksum_document(tree)
    )


def test_nfc_normalized_keys(tree: IntegrityConfig):
    (tree.root / "cafe\u0301.txt").write_text("x")  # NFD on disk
    assert "caf\u00e9.txt" in hash_tree(tree)


def test_unmodified_tree_verifies(tree: IntegrityConfig):
    verify_tree(tree, signed(tree))


def test_modified_file_detected(tree: IntegrityConfig):
    manifest = signed(tree)
    (tree.root / "core/views.py").write_text("print('evil')\n")
    with pytest.raises(ValidationFailure) as info:
        verify_tree(tree, manifest)
    assert info.value.code is ErrorCode.CHECKSUM_MISMATCH
    assert "core/views.py" in info.value.detail


def test_missing_file_detected(tree: IntegrityConfig):
    manifest = signed(tree)
    (tree.root / "main.py").unlink()
    with pytest.raises(ValidationFailure) as info:
        verify_tree(tree, manifest)
    assert info.value.code is ErrorCode.PROTECTED_FILE_MISSING
    assert "main.py" in info.value.detail


def test_unexpected_file_detected(tree: IntegrityConfig):
    manifest = signed(tree)
    (tree.root / "core/backdoor.py").write_text("x")
    with pytest.raises(ValidationFailure) as info:
        verify_tree(tree, manifest)
    assert info.value.code is ErrorCode.UNEXPECTED_PROTECTED_FILE
    assert "core/backdoor.py" in info.value.detail


def test_excluded_paths_ignored(tree: IntegrityConfig):
    manifest = signed(tree)
    (tree.root / "media/x.png").write_bytes(b"x")
    (tree.root / "core/m.pyc").write_bytes(b"x")
    verify_tree(tree, manifest)


def test_manifests_themselves_excluded(tree: IntegrityConfig):
    config = make_config(tree.root, exclude=["media/**"])  # no explicit manifest excludes
    for name in (
        "checksums.json",
        "checksums.json.sig",
        "runtime-manifest.json",
        "runtime-manifest.json.sig",
    ):
        (config.root / "lokstep" / name).write_text("{}")
    manifest = signed(config)
    assert not any(path.startswith("lokstep/") for path in manifest["files"])
    (config.root / "lokstep/checksums.json").write_text("changed")
    verify_tree(config, manifest)


def test_manifest_globs_win_over_local_config(tree: IntegrityConfig):
    """An attacker editing lokstep.toml cannot widen the excludes: the signed globs apply."""
    manifest = signed(tree)
    loose = make_config(tree.root, exclude=["**/*"])
    (tree.root / "core/views.py").write_text("tampered")
    assert code_of(loose, manifest) is ErrorCode.CHECKSUM_MISMATCH


def test_exclude_wins_over_include(tree: IntegrityConfig):
    config = make_config(tree.root, include=["core/**"], exclude=["core/views.py"])
    assert hash_tree(config) == {}


def test_no_newline_normalization(tree: IntegrityConfig):
    (tree.root / "main.py").write_bytes(b"a\nb\n")
    manifest = signed(tree)
    assert manifest["files"]["main.py"] == SHA(b"a\nb\n").hexdigest()
    (tree.root / "main.py").write_bytes(b"a\r\nb\r\n")
    assert code_of(tree, manifest) is ErrorCode.CHECKSUM_MISMATCH


def test_large_file_chunked(tree: IntegrityConfig):
    blob = os.urandom(3 * 1024 * 1024 + 17)
    (tree.root / "big.bin").write_bytes(blob)
    assert hash_tree(tree)["big.bin"] == SHA(blob).hexdigest()


def test_symlink_recorded_not_followed(tree: IntegrityConfig, tmp_path: Path):
    secret = tmp_path / "outside.txt"
    secret.write_text("secret")
    (tree.root / "ln").symlink_to(secret)
    (tree.root / "dirlink").symlink_to(tmp_path)  # a symlinked directory: a link, not descended
    (tree.root / "dangling").symlink_to("/nowhere/at/all")
    manifest = signed(tree)
    files = manifest["files"]
    assert files["ln"] == f"link:{secret}"
    assert files["dirlink"] == f"link:{tmp_path}"
    assert files["dangling"] == "link:/nowhere/at/all"
    assert not any(path.startswith("dirlink/") for path in files)
    verify_tree(tree, manifest)
    (tree.root / "ln").unlink()
    (tree.root / "ln").symlink_to(tmp_path / "other")
    with pytest.raises(ValidationFailure) as info:
        verify_tree(tree, manifest)
    assert info.value.code is ErrorCode.CHECKSUM_MISMATCH and "ln" in info.value.detail


def test_file_swapped_for_symlink_is_mismatch(tree: IntegrityConfig, tmp_path: Path):
    manifest = signed(tree)
    (tree.root / "main.py").unlink()
    (tree.root / "main.py").symlink_to(tree.root / "core/views.py")
    assert code_of(tree, manifest) is ErrorCode.CHECKSUM_MISMATCH


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")
def test_unreadable_file_is_mismatch_not_crash(tree: IntegrityConfig):
    manifest = signed(tree)
    target = tree.root / "core/views.py"
    target.chmod(0)
    try:
        with pytest.raises(ValidationFailure) as info:
            verify_tree(tree, manifest)
    finally:
        target.chmod(0o644)
    assert info.value.code is ErrorCode.CHECKSUM_MISMATCH
    assert "core/views.py" in info.value.detail


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")
def test_hash_tree_unreadable_file_is_a_clear_error(tree: IntegrityConfig):
    target = tree.root / "core/views.py"
    target.chmod(0)
    try:
        with pytest.raises(HashError, match="core/views.py"):
            hash_tree(tree)
    finally:
        target.chmod(0o644)


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")
def test_unreadable_directory_is_mismatch(tree: IntegrityConfig):
    manifest = signed(tree)
    (tree.root / "core").chmod(0)
    try:
        assert code_of(tree, manifest) is ErrorCode.CHECKSUM_MISMATCH
    finally:
        (tree.root / "core").chmod(0o755)


def test_fifo_is_ignored_not_opened(tree: IntegrityConfig):
    os.mkfifo(tree.root / "pipe")
    assert "pipe" not in hash_tree(tree)
    verify_tree(tree, signed(tree))


@pytest.mark.parametrize(
    "bad", ["../x", "/etc/passwd", "a/../../x", "a//b", "./a", "a\\b", "", "a/./b"]
)
def test_manifest_path_traversal_rejected(tree: IntegrityConfig, bad: str):
    manifest = signed(tree)
    manifest["files"][bad] = "0" * 64
    assert code_of(tree, manifest) is ErrorCode.CHECKSUM_MANIFEST_INVALID


def test_manifest_with_bad_digest_rejected(tree: IntegrityConfig):
    manifest = signed(tree)
    manifest["files"]["main.py"] = "XYZ"
    assert code_of(tree, manifest) is ErrorCode.CHECKSUM_MANIFEST_INVALID


def test_verify_never_reads_manifest_named_paths(tree: IntegrityConfig, tmp_path: Path):
    manifest = signed(tree)
    manifest["files"]["../outside.txt"] = "0" * 64
    (tmp_path / "outside.txt").write_text("x")
    assert code_of(tree, manifest) is ErrorCode.CHECKSUM_MANIFEST_INVALID


# --- site-packages ---------------------------------------------------------------------------


@pytest.fixture
def site(tmp_path: Path) -> IntegrityConfig:
    root = tmp_path / "app"
    root.mkdir()
    (root / "main.py").write_text("x")
    purelib = tmp_path / "site-packages"
    (purelib / "lokstep_runtime").mkdir(parents=True)
    (purelib / "lokstep_runtime/__init__.py").write_text("rt")
    (purelib / "lokstep_runtime/__pycache__").mkdir()
    (purelib / "lokstep_runtime/__pycache__/m.cpython-311.pyc").write_bytes(b"c")
    (purelib / "django").mkdir()
    (purelib / "django/core.py").write_text("dj")
    (purelib / "django/core.pyc").write_bytes(b"c")
    return make_config(root, purelib=purelib, protect_site_packages=True)


def test_site_packages_protected_and_keyed(site: IntegrityConfig):
    files = hash_tree(site)
    assert set(files) == {
        "main.py",
        "@site-packages/lokstep_runtime/__init__.py",
        "@site-packages/django/core.py",
    }
    verify_tree(site, signed(site))


def test_site_packages_tamper_detected(site: IntegrityConfig):
    manifest = signed(site)
    (site.purelib / "django/core.py").write_text("evil")  # type: ignore[operator]
    with pytest.raises(ValidationFailure) as info:
        verify_tree(site, manifest)
    assert info.value.code is ErrorCode.CHECKSUM_MISMATCH
    assert "@site-packages/django/core.py" in info.value.detail


def test_site_packages_new_file_detected(site: IntegrityConfig):
    manifest = signed(site)
    (site.purelib / "evil.pth").write_text("import os")  # type: ignore[operator]
    assert code_of(site, manifest) is ErrorCode.UNEXPECTED_PROTECTED_FILE


def test_site_packages_opt_out_still_covers_runtime(site: IntegrityConfig):
    config = make_config(site.root, purelib=site.purelib, protect_site_packages=False)
    assert set(hash_tree(config)) == {"main.py", "@site-packages/lokstep_runtime/__init__.py"}
    manifest = signed(config)
    (site.purelib / "django/core.py").write_text("changed")  # type: ignore[operator]
    verify_tree(config, manifest)
    (site.purelib / "lokstep_runtime/__init__.py").write_text("patched")  # type: ignore[operator]
    assert code_of(config, manifest) is ErrorCode.CHECKSUM_MISMATCH


def test_purelib_under_root_not_double_counted(tmp_path: Path):
    root = tmp_path / "app"
    purelib = root / ".venv/lib/python3.11/site-packages"
    (purelib / "lokstep_runtime").mkdir(parents=True)
    (purelib / "lokstep_runtime/__init__.py").write_text("rt")
    (root / "main.py").write_text("x")
    config = make_config(root, purelib=purelib, protect_site_packages=True)
    files = hash_tree(config)
    assert set(files) == {"main.py", "@site-packages/lokstep_runtime/__init__.py"}
    verify_tree(config, signed(config))


def test_effective_globs_always_add_manifest_and_site_rules(tree: IntegrityConfig):
    include, exclude = effective_globs(tree)
    assert "@site-packages/lokstep_runtime/**" in include
    assert "lokstep/runtime-manifest.json" in exclude
    assert "@site-packages/**/*.pyc" in exclude
    assert effective_globs(make_config(tree.root, protect_site_packages=True))[0][-1] == (
        "@site-packages/**"
    )


# --- performance -----------------------------------------------------------------------------


@pytest.mark.slow
def test_large_tree_under_5s(tmp_path: Path):
    root = tmp_path / "app"
    purelib = tmp_path / "site-packages"
    for index in range(20_000):
        directory = purelib / f"pkg{index % 400}" / f"sub{index % 7}"
        directory.mkdir(parents=True, exist_ok=True)
        (directory / f"m{index}.py").write_bytes(b"x = %d\n" % index)
    root.mkdir()
    (root / "main.py").write_text("x")
    config = make_config(root, purelib=purelib, protect_site_packages=True)
    started = time.monotonic()
    manifest = signed(config)
    verify_tree(config, manifest)
    elapsed = time.monotonic() - started
    assert len(manifest["files"]) == 20_001
    assert elapsed < 5, f"hash+verify of 20k files took {elapsed:.1f}s"


# --- signed-manifest policy checks -------------------------------------------------------------


def load_signed(directory: Path, root: Root, runtime: dict, checksums: dict):
    write_manifests(directory, root=root, runtime=runtime, checksums=checksums)
    keyring = root.keyring()
    runtime_manifest_ = load_runtime_manifest(directory, keyring, DEFAULT_APP_ID)
    return runtime_manifest_, load_checksum_manifest(directory, keyring, runtime_manifest_)


def test_verify_integrity_ok(tree: IntegrityConfig, tmp_path: Path):
    root = Root()
    runtime, checksums = load_signed(
        tmp_path / "m",
        root,
        runtime_manifest(),
        {**checksum_manifest(), **signed(tree), "root": str(tree.root)},
    )
    verify_integrity(tree, runtime, checksums)


def test_verify_integrity_rejects_root_mismatch(tree: IntegrityConfig, tmp_path: Path):
    runtime, checksums = load_signed(
        tmp_path / "m",
        Root(),
        runtime_manifest(),
        {**checksum_manifest(), **signed(tree), "root": "/other"},
    )
    with pytest.raises(ValidationFailure) as info:
        verify_integrity(tree, runtime, checksums)
    assert info.value.code is ErrorCode.CHECKSUM_MANIFEST_INVALID


@pytest.mark.parametrize("field_name", ["algorithm", "manifest"])
def test_verify_integrity_rejects_policy_mismatch(
    tree: IntegrityConfig, tmp_path: Path, field_name
):
    runtime_doc = runtime_manifest()
    runtime_doc["policy"]["integrity"][field_name] = (
        "md5" if field_name == "algorithm" else "x.json"
    )
    runtime, checksums = load_signed(
        tmp_path / "m",
        Root(),
        runtime_doc,
        {**checksum_manifest(), **signed(tree), "root": str(tree.root)},
    )
    with pytest.raises(ValidationFailure) as info:
        verify_integrity(tree, runtime, checksums)
    assert info.value.code is ErrorCode.CHECKSUM_MANIFEST_INVALID


# --- CLI -------------------------------------------------------------------------------------


@pytest.fixture
def cli_env(tree: IntegrityConfig, tmp_path: Path, monkeypatch):
    """A signed image: config file, keyring override, four manifest files."""
    root = Root()
    config_path = tmp_path / "lokstep.toml"
    config_path.write_text(
        f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\nroot = "{tree.root}"\n'
        '[integrity]\ninclude = ["**/*"]\nexclude = ["media/**"]\nprotect_site_packages = false\n'
    )
    config = load_config(config_path)
    config = IntegrityConfig(**{**config.__dict__, "purelib": tree.root.parent / "nope"})
    keyring_path = tmp_path / "keyring.json"
    keyring_path.write_text(json.dumps(root.keyring_json()))
    monkeypatch.setenv("LOKSTEP_RUNTIME_KEYRING", str(keyring_path))
    manifests = tree.root / "lokstep"
    document = {**checksum_manifest(), **signed(config), "root": str(tree.root)}
    write_manifests(manifests, root=root, runtime=runtime_manifest(), checksums=document)
    return config_path, manifests


def test_cli_hash_prints_canonical_json(
    tree: IntegrityConfig, tmp_path: Path, capfdbinary, monkeypatch
):
    config_path = tmp_path / "l.toml"
    config_path.write_text(
        f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\nroot = "{tree.root}"\n'
        "[integrity]\nprotect_site_packages = false\n"
    )
    monkeypatch.setattr(
        "lokstep_runtime.integrity.config.resolve_purelib", lambda c: tmp_path / "no"
    )
    assert main(["hash", "--config", str(config_path)]) == 0
    out = capfdbinary.readouterr().out
    document = json.loads(out)
    assert out == canonicalize(document)
    assert list(document) == ["algorithm", "exclude", "files", "include"]
    assert document["algorithm"] == "sha256"
    assert document["files"]["main.py"] == SHA(b"print('hi')\n").hexdigest()


def test_cli_verify_ok(cli_env, capsys):
    config_path, manifests = cli_env
    assert (
        main(
            ["verify", "--dir", str(manifests), "--config", str(config_path), "--offline-integrity"]
        )
        == 0
    )
    assert capsys.readouterr().err == ""


def test_cli_exit_code_2_on_integrity_failure(cli_env, tree: IntegrityConfig, capsys):
    config_path, manifests = cli_env
    (tree.root / "main.py").write_text("tampered")
    status = main(
        ["verify", "--dir", str(manifests), "--config", str(config_path), "--offline-integrity"]
    )
    err = capsys.readouterr().err
    assert status == 2
    assert err.count("\n") == 1 and err.startswith("lokstep-runtime: CHECKSUM_MISMATCH: ")
    assert "main.py" in err and "Traceback" not in err


def test_cli_exit_code_4_on_bad_config(cli_env, capsys):
    config_path, manifests = cli_env
    config_path.write_text("[lokstep\n")
    status = main(
        ["verify", "--dir", str(manifests), "--config", str(config_path), "--offline-integrity"]
    )
    err = capsys.readouterr().err
    assert status == 4 and "BUILD_IDENTITY_INVALID" in err and "Traceback" not in err


def test_cli_exit_code_4_on_missing_manifest(cli_env, capsys, tmp_path: Path):
    config_path, _ = cli_env
    status = main(
        [
            "verify",
            "--dir",
            str(tmp_path / "empty"),
            "--config",
            str(config_path),
            "--offline-integrity",
        ]
    )
    assert status == 4 and "MANIFEST_NOT_FOUND" in capsys.readouterr().err


def test_cli_ignores_keyring_override_without_permission(cli_env, monkeypatch, capsys):
    config_path, manifests = cli_env
    monkeypatch.delenv("PYTEST_CURRENT_TEST")
    monkeypatch.delenv("LOKSTEP_DEV_MODE", raising=False)
    status = main(
        ["verify", "--dir", str(manifests), "--config", str(config_path), "--offline-integrity"]
    )
    assert status == 4  # the production keyring does not know the test root


def test_cli_unexpected_error_is_exit_5_without_traceback(cli_env, monkeypatch, capsys):
    config_path, manifests = cli_env

    def boom(*_args, **_kwargs):
        raise RuntimeError("kaboom")

    monkeypatch.setattr("lokstep_runtime.cli.verify_integrity", boom)
    status = main(
        ["verify", "--dir", str(manifests), "--config", str(config_path), "--offline-integrity"]
    )
    err = capsys.readouterr().err
    assert (
        status == 5
        and err.startswith("lokstep-runtime: INTERNAL_ERROR: ")
        and "Traceback" not in err
    )


def test_cli_hash_error_is_exit_5(tree: IntegrityConfig, tmp_path: Path, monkeypatch, capsys):
    config_path = tmp_path / "l.toml"
    config_path.write_text(
        f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\nroot = "{tmp_path / "missing-root"}"\n'
        "[integrity]\nprotect_site_packages = false\n"
    )
    assert main(["hash", "--config", str(config_path)]) == 5
    assert "Traceback" not in capsys.readouterr().err


def test_cli_usage_error_is_exit_4_not_2(capsys):
    with pytest.raises(SystemExit) as info:
        main(["verify", "--bogus"])
    assert info.value.code == 4
