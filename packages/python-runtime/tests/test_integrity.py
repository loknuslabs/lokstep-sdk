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

from lokstep_runtime import _testing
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
from lokstep_runtime.integrity._glob import unsafe_exclude_reason
from lokstep_runtime.integrity._walk import glob_to_regex
from lokstep_runtime.manifest import canonicalize, load_checksum_manifest, load_runtime_manifest

SHA = hashlib.sha256


def make_config(root: Path, **overrides) -> IntegrityConfig:
    purelib = overrides.get("purelib")
    if purelib is None:
        purelib = root.parent / "site-packages"
        (purelib / "lokstep_runtime").mkdir(parents=True, exist_ok=True)
        (purelib / "lokstep_runtime/__init__.py").write_text("runtime")
    values = {
        "app_id": DEFAULT_APP_ID,
        "root": root,
        "protect_site_packages": False,
        "purelib": purelib,
        "platlib": purelib,
        "include": ["**/*"],
        "exclude": ["media/**", "lokstep/checksums.json"],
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
    assert files.pop("@site-packages/lokstep_runtime/__init__.py")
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
    (tree.root / "core/notes.txt").write_text("notes")
    config = make_config(tree.root, include=["core/**"], exclude=["core/notes.txt"])
    assert set(hash_tree(config)) == {
        "core/views.py",
        "@site-packages/lokstep_runtime/__init__.py",
    }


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
    purelib = tmp_path / "sp"
    (purelib / "lokstep_runtime").mkdir(parents=True)
    (purelib / "lokstep_runtime/__init__.py").write_text("rt")
    (purelib / "lokstep_runtime/__pycache__").mkdir()
    (purelib / "lokstep_runtime/__pycache__/m.cpython-311.pyc").write_bytes(b"c")
    (purelib / "django").mkdir()
    (purelib / "django/core.py").write_text("dj")
    return make_config(root, purelib=purelib, platlib=purelib, protect_site_packages=True)


def test_site_packages_protected_and_keyed(site: IntegrityConfig):
    files = hash_tree(site)
    assert set(files) == {
        "main.py",
        "@site-packages/lokstep_runtime/__init__.py",
        "@site-packages/lokstep_runtime/__pycache__/m.cpython-311.pyc",
        "@site-packages/django/core.py",
    }
    verify_tree(site, signed(site))


def test_site_packages_tamper_detected(site: IntegrityConfig):
    manifest = signed(site)
    (site.purelib / "django/core.py").write_text("evil")
    with pytest.raises(ValidationFailure) as info:
        verify_tree(site, manifest)
    assert info.value.code is ErrorCode.CHECKSUM_MISMATCH
    assert "@site-packages/django/core.py" in info.value.detail


def test_site_packages_new_file_detected(site: IntegrityConfig):
    manifest = signed(site)
    (site.purelib / "evil.pth").write_text("import os")
    assert code_of(site, manifest) is ErrorCode.UNEXPECTED_PROTECTED_FILE


def test_site_packages_opt_out_still_covers_runtime_hooks_and_dependencies(site: IntegrityConfig):
    purelib = site.purelib
    for name in ("cryptography/__init__.py", "httpx/_client.py", "_cffi_backend.cpython-311.so"):
        (purelib / name).parent.mkdir(parents=True, exist_ok=True)
        (purelib / name).write_text("dep")
    (purelib / "demo.pth").write_text("import demo")
    (purelib / "sitecustomize.py").write_text("hook")
    (purelib / "usercustomize.py").write_text("hook")
    config = make_config(site.root, purelib=purelib, platlib=purelib, protect_site_packages=False)
    keys = set(hash_tree(config))
    assert {
        "@site-packages/lokstep_runtime/__init__.py",
        "@site-packages/lokstep_runtime/__pycache__/m.cpython-311.pyc",
        "@site-packages/cryptography/__init__.py",
        "@site-packages/httpx/_client.py",
        "@site-packages/_cffi_backend.cpython-311.so",
        "@site-packages/demo.pth",
        "@site-packages/sitecustomize.py",
        "@site-packages/usercustomize.py",
    } <= keys
    assert "@site-packages/django/core.py" not in keys
    manifest = signed(config)
    (purelib / "django/core.py").write_text("changed")  # unprotected package
    verify_tree(config, manifest)
    for name in ("cryptography/__init__.py", "demo.pth", "sitecustomize.py"):
        (purelib / name).write_text("patched")
        assert code_of(config, manifest) is ErrorCode.CHECKSUM_MISMATCH
        (purelib / name).write_text("dep" if "/" in name else "x")
        manifest = signed(config)
    (purelib / "lokstep_runtime/__init__.py").write_text("patched")
    assert code_of(config, manifest) is ErrorCode.CHECKSUM_MISMATCH


def test_runtime_closure_globs_use_metadata_and_fallback():
    from lokstep_runtime.integrity.config import runtime_closure_globs

    globs = runtime_closure_globs()
    for expected in (
        "lokstep_runtime/**",
        "cryptography/**",
        "httpx/**",
        "_cffi_backend*",
        "*.pth",
    ):
        assert expected in globs
    assert "sitecustomize.py" in globs and "usercustomize.py" in globs


def test_purelib_under_root_not_double_counted(tmp_path: Path):
    root = tmp_path / "app"
    purelib = root / ".venv/lib/python3.11/site-packages"
    (purelib / "lokstep_runtime").mkdir(parents=True)
    (purelib / "lokstep_runtime/__init__.py").write_text("rt")
    (root / "main.py").write_text("x")
    config = make_config(root, purelib=purelib, platlib=purelib, protect_site_packages=True)
    files = hash_tree(config)
    assert set(files) == {"main.py", "@site-packages/lokstep_runtime/__init__.py"}
    verify_tree(config, signed(config))


def test_platlib_walked_when_different(site: IntegrityConfig, tmp_path: Path):
    platlib = tmp_path / "lib64"
    (platlib / "cryptography/hazmat/bindings").mkdir(parents=True)
    (platlib / "cryptography/hazmat/bindings/_rust.abi3.so").write_bytes(b"\x7fELF")
    config = make_config(
        site.root, purelib=site.purelib, platlib=platlib, protect_site_packages=False
    )
    files = hash_tree(config)
    assert "@platlib/cryptography/hazmat/bindings/_rust.abi3.so" in files
    manifest = signed(config)
    (platlib / "cryptography/hazmat/bindings/_rust.abi3.so").write_bytes(b"evil")
    assert code_of(config, manifest) is ErrorCode.CHECKSUM_MISMATCH


def test_hash_fails_when_runtime_missing_from_site_packages(tmp_path: Path):
    root = tmp_path / "app"
    root.mkdir()
    empty = tmp_path / "empty-sp"
    empty.mkdir()
    config = make_config(root, purelib=empty, platlib=empty)
    with pytest.raises(HashError, match="lokstep_runtime"):
        hash_tree(config)


def test_effective_globs_always_add_manifest_and_site_rules(tree: IntegrityConfig):
    include, exclude = effective_globs(tree)
    assert "@site-packages/lokstep_runtime/**" in include
    assert "@site-packages/*.pth" in include and "@platlib/cryptography/**" in include
    assert "lokstep/runtime-manifest.json" in exclude
    assert not any(glob.endswith(".pyc") or "__pycache__" in glob for glob in exclude)
    protecting = effective_globs(make_config(tree.root, protect_site_packages=True))[0]
    assert "@site-packages/**" in protecting and "@platlib/**" in protecting


# --- bytecode (R24) ----------------------------------------------------------------------------


def test_crafted_pycache_pyc_added_after_hashing_is_unexpected(tree: IntegrityConfig):
    manifest = signed(tree)
    (tree.root / "core/__pycache__").mkdir()
    (tree.root / "core/__pycache__/views.cpython-311.pyc").write_bytes(b"crafted")
    with pytest.raises(ValidationFailure) as info:
        verify_tree(tree, manifest)
    assert info.value.code is ErrorCode.UNEXPECTED_PROTECTED_FILE
    assert "views.cpython-311.pyc" in info.value.detail and "compileall" in info.value.detail


def test_modified_hashed_pyc_is_mismatch(tree: IntegrityConfig):
    (tree.root / "core/__pycache__").mkdir()
    pyc = tree.root / "core/__pycache__/views.cpython-311.pyc"
    pyc.write_bytes(b"original")
    manifest = signed(tree)
    assert "core/__pycache__/views.cpython-311.pyc" in manifest["files"]
    pyc.write_bytes(b"patched!")
    assert code_of(tree, manifest) is ErrorCode.CHECKSUM_MISMATCH


def test_sourceless_pyc_is_unexpected(tree: IntegrityConfig):
    manifest = signed(tree)
    (tree.root / "shadow.pyc").write_bytes(b"x")
    assert code_of(tree, manifest) is ErrorCode.UNEXPECTED_PROTECTED_FILE


def test_sourceless_pyc_is_unexpected_even_when_listed(tree: IntegrityConfig):
    manifest = signed(tree)
    manifest["files"]["shadow.pyc"] = "0" * 64
    assert code_of(tree, manifest) is ErrorCode.UNEXPECTED_PROTECTED_FILE


def test_hash_refuses_sourceless_pyc(tree: IntegrityConfig):
    (tree.root / "shadow.pyc").write_bytes(b"x")
    with pytest.raises(HashError, match=r"shadow\.pyc"):
        hash_tree(tree)


# --- fail-closed edges ---------------------------------------------------------------------------


def test_directory_replaced_by_symlink_is_detected(tree: IntegrityConfig, tmp_path: Path):
    manifest = signed(tree)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (elsewhere / "views.py").write_text("print('views')\n")
    for child in (tree.root / "core").iterdir():
        child.unlink()
    (tree.root / "core").rmdir()
    (tree.root / "core").symlink_to(elsewhere)
    with pytest.raises(ValidationFailure) as info:
        verify_tree(tree, manifest)
    # "core" is now a link the manifest never listed (sorts before core/views.py).
    assert info.value.code is ErrorCode.UNEXPECTED_PROTECTED_FILE
    assert "'core'" in info.value.detail


def _make_twins_or_skip(root: Path, *, first_only: bool = False) -> None:
    (root / "caf\u00e9.txt").write_text("a")
    if first_only:
        return
    (root / "cafe\u0301.txt").write_text("b")
    names = {entry.name for entry in os.scandir(root)}
    if not {"caf\u00e9.txt", "cafe\u0301.txt"} <= names:
        pytest.skip("filesystem normalizes Unicode names (e.g. APFS); runs on Linux")


def test_nfc_nfd_twin_of_protected_file_is_refused(tree: IntegrityConfig):
    # Signed with the NFC name protected; an NFD twin added afterwards shares its NFC key.
    _make_twins_or_skip(tree.root, first_only=True)
    manifest = signed(tree)
    _make_twins_or_skip(tree.root)
    with pytest.raises(HashError, match="NFC"):
        hash_tree(tree)
    assert code_of(tree, manifest) is ErrorCode.UNEXPECTED_PROTECTED_FILE


def test_nfc_nfd_twins_under_a_signed_exclude_are_not_protected(tree: IntegrityConfig):
    # Excluded paths are unprotected by design (importable files can never be excluded, rulings
    # R35/R36), so twins there are accepted at hash time and at verify time alike.
    _make_twins_or_skip(tree.root)
    manifest = signed(make_config(tree.root, exclude=["media/**", "caf*.txt"]))
    verify_tree(tree, manifest)


def test_walker_oserror_on_entry_is_tree_error(tree: IntegrityConfig, monkeypatch):
    from lokstep_runtime.integrity import _walk

    class Boom:
        name = "x"
        path = str(tree.root / "x")

        def is_symlink(self):
            raise PermissionError(13, "denied")

    class Scan:
        def __enter__(self):
            return iter([Boom()])

        def __exit__(self, *exc):
            return False

    monkeypatch.setattr(_walk.os, "scandir", lambda path: Scan())
    with pytest.raises(_walk.TreeError, match="cannot inspect"):
        list(_walk.walk_tree(tree.root, "", _walk.compile_matcher(["**/*"], [])))


def test_bad_glob_in_signed_manifest_is_manifest_invalid(tree: IntegrityConfig):
    manifest = signed(tree)
    manifest["include"] = [*manifest["include"], "[z-a].py"]
    assert code_of(tree, manifest) is ErrorCode.CHECKSUM_MANIFEST_INVALID


def test_bad_glob_in_config_is_identity_invalid(tmp_path: Path):
    toml = f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\n[integrity]\nexclude = ["[z-a]"]\n'
    with pytest.raises(ValidationFailure) as info:
        load_config(write_toml(tmp_path / "l.toml", toml))
    assert info.value.code is ErrorCode.BUILD_IDENTITY_INVALID


# --- R35: excludes may not target importable files or bytecode caches ------------------------

IMPORTABLE_EXCLUDES = [
    "**/*.pyc",
    "**/__pycache__/**",
    "core/__pycache__/*",
    "core/secret_*.py",
    "*.so",
    "foo.pth",
    "x.py",
    "**/*.pyd",
    "*.cpython-312-x86_64-linux-gnu.so",
    "**/*.p?",
    "**/*.py[cd]",
    "core/*",
    "*",
    "**",
    "*.log*",
    "[a-z]*",
    "*/**",
    "**/**",
    "__py*/**",
    "**/*cache*/x.txt",
    "@site-packages/**",
    "@platlib/**",
    "@site-packages/*.pth",
    "@site-packages/evil/*.py",
    "@site-packages/.*.pth",
    "core/*/**",
    "core/**/**",
    # Fix round 1, Important 1: a character class spanning "/" (one class to the regex).
    "**/*[./]py",
    "**/*[./]pyc",
    "**/__pycache_[_/]/**",
    # R37 (M1): stems outside printable ASCII.
    "\u00e9*",
    "Caf\u00e9*",
    "[! -~]*.py",
    "[!\x01-\x7f]*.py",
    # Fix round 2: a site directory runs a file named exactly ".pth" (empty stem).
    "@site-packages/.pth",
    "@platlib/.pth",
    "@site-packages/?pth",
    "@site-packages/[.]pth",
    "@site-packages/?[p]th",
    "@site-packages/[!a]pth",
    "@site-packages/.[p]th",
    "@site-packages/[.-0]pth",
]
ALLOWED_EXCLUDES = [
    "media/**",
    "staticfiles/**",
    "runtime/**",
    "logs/**",
    ".env*",
    "*.log",
    "**/*.txt",
    "docs/*.md",
    "src/x",
    "caf*.txt",
    ".venv/**",
    "**/node_modules/**",
    "core/static/**",
    "@site-packages/somepkg/**",
    "*.py.orig",
    ".*.py",
    "lokstep/checksums.json",
    "lokstep/checksums.json.sig",
    "lokstep/runtime-manifest.json",
    "lokstep/runtime-manifest.json.sig",
    "media/Caf\u00e9/**",
    ".pth",  # under the app root a bare ".pth" is not a startup hook, and not a module
    ".py",
    "@site-packages/.py",  # an empty module name is not importable
    "docs/\u00e9t\u00e9.md",
]


@pytest.mark.parametrize("glob", IMPORTABLE_EXCLUDES)
def test_r35_importable_exclude_is_detected(glob: str):
    assert unsafe_exclude_reason(glob) is not None


@pytest.mark.parametrize("glob", ALLOWED_EXCLUDES)
def test_r35_harmless_exclude_is_allowed(glob: str):
    assert unsafe_exclude_reason(glob) is None


def test_r35_built_in_excludes_are_allowed():
    from lokstep_runtime.integrity.config import DEFAULT_EXCLUDE, MANIFEST_EXCLUDES

    assert [
        glob for glob in (*DEFAULT_EXCLUDE, *MANIFEST_EXCLUDES) if unsafe_exclude_reason(glob)
    ] == []


@pytest.mark.parametrize("glob", ["**/*.pyc", "**/__pycache__/**", "core/secret_*.py", "*.so"])
def test_r35_importable_exclude_in_config_is_identity_invalid(tmp_path: Path, glob: str):
    toml = (
        f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\n[integrity]\nexclude = ["media/**", "{glob}"]\n'
    )
    with pytest.raises(ValidationFailure) as info:
        load_config(write_toml(tmp_path / "l.toml", toml))
    assert info.value.code is ErrorCode.BUILD_IDENTITY_INVALID
    assert glob in info.value.detail


@pytest.mark.parametrize("glob", ["**/*.pyc", "**/__pycache__/**", "foo.pth"])
def test_r35_importable_exclude_refuses_to_hash(tree: IntegrityConfig, glob: str):
    config = make_config(tree.root, exclude=["media/**", glob])
    with pytest.raises(HashError) as info:
        hash_tree(config)
    assert glob in str(info.value)
    with pytest.raises(HashError):
        build_checksum_document(config)


@pytest.mark.parametrize("glob", ["**/*.pyc", "**/__pycache__/**", "core/secret_*.py"])
def test_r35_importable_exclude_in_signed_manifest_is_manifest_invalid(
    tree: IntegrityConfig, glob: str
):
    manifest = signed(tree)
    manifest["exclude"] = [*manifest["exclude"], glob]
    with pytest.raises(ValidationFailure) as info:
        verify_tree(tree, manifest)
    assert info.value.code is ErrorCode.CHECKSUM_MANIFEST_INVALID
    assert glob in info.value.detail


def test_r35_excluded_bytecode_cannot_hide_a_tampered_pyc(tree: IntegrityConfig):
    """The attack R35 closes: a signed '**/__pycache__/**' would leave every .pyc unverified."""
    (tree.root / "core/__pycache__").mkdir()
    (tree.root / "core/__pycache__/views.cpython-311.pyc").write_bytes(b"crafted")
    manifest = signed(tree)
    manifest["exclude"] = [*manifest["exclude"], "**/__pycache__/**"]
    del manifest["files"]["core/__pycache__/views.cpython-311.pyc"]
    assert code_of(tree, manifest) is ErrorCode.CHECKSUM_MANIFEST_INVALID


@pytest.mark.parametrize(("glob", "path"), [("a[!x]b", "a/b"), ("a[^x]b", "a/b")])
def test_character_classes_never_match_slash(glob: str, path: str):
    assert not re.fullmatch(glob_to_regex(glob), path, re.DOTALL)


INVALID_CLASS_GLOBS = ["*[z-a]py", "[a-\\]py", "x[9-0]", "@site-packages/[z-a].pth"]


@pytest.mark.parametrize("glob", INVALID_CLASS_GLOBS)
def test_r38_reversed_ranges_are_glob_errors_everywhere(tree: IntegrityConfig, glob: str):
    from lokstep_runtime.integrity._glob import GlobError

    with pytest.raises(GlobError):
        glob_to_regex(glob)
    assert unsafe_exclude_reason(glob) is not None  # a reason, never re.error
    with pytest.raises(HashError):
        hash_tree(make_config(tree.root, exclude=["media/**", glob]))
    manifest = signed(tree)
    manifest["exclude"] = [*manifest["exclude"], glob]
    assert code_of(tree, manifest) is ErrorCode.CHECKSUM_MANIFEST_INVALID


def test_r38_a_regex_error_while_verifying_is_manifest_invalid(tree: IntegrityConfig, monkeypatch):
    from lokstep_runtime.integrity import verifier

    def broken(*args, **kwargs):
        raise re.error("bad class")

    monkeypatch.setattr(verifier, "protected_entries", broken)
    assert code_of(tree, signed(tree)) is ErrorCode.CHECKSUM_MANIFEST_INVALID


# Single-segment class forms: glob_to_regex must agree with fnmatch (R38).
FNMATCH_FORMS = [
    "[abc]",
    "[!abc]",
    "[a-c]",
    "[!a-c]",
    "[-a]",
    "[a-]",
    "[!-a]",
    "[!a-]",
    "[!-z]",
    "[!--0]",
    "[--0]",
    "[.-0]",
    "[]a]",
    "[!]a]",
    "[]]",
    "[!]]",
    "[]",
    "[!]",
    "[",
    "x[",
    "[x",
    "[^x]",
    "[^]",
    "[\\]",
    "[\\a]",
    "[a-c-e]",
    "[!a-c-e]",
    "[*]",
    "[?]",
    "[.]",
    "[!.]",
    "[\u00e9-\u00fc]",
    "[!\u00e9]",
    "x[ab]y",
    "[ab][!c]",
    "*[!-z]",
    "?[]x]?",
]


@pytest.mark.parametrize("glob", FNMATCH_FORMS)
def test_r38_classes_follow_fnmatch(glob: str):
    import fnmatch

    chars = [chr(code) for code in range(0x20, 0x7F) if chr(code) != "/"]
    chars += ["\u00e9", "\u00f0", "\u00fc", "\u00fd"]
    names = set(chars)
    names |= {a + b for a in "ab-z]x[" for b in "abcxyz-.]["}
    names |= {glob, "x[", "[x", "[]", "[!]", "[^]", "xaby", "xcy", "ac", "ab", "a]x", "a]xb"}
    pattern = glob_to_regex(glob)
    for name in sorted(names):
        expected = fnmatch.fnmatchcase(name, glob)
        assert bool(re.fullmatch(pattern, name, re.DOTALL)) is expected, (glob, name)


SLASH_CLASSES = ["a[/]b", "**/*[./]py", "**/*[./]pyc", "**/__pycache_[_/]/**", "x[!a/]y"]


@pytest.mark.parametrize("glob", SLASH_CLASSES)
def test_a_character_class_containing_a_slash_is_refused(glob: str):
    from lokstep_runtime.integrity._glob import GlobError

    with pytest.raises(GlobError, match="/"):
        glob_to_regex(glob)


@pytest.mark.parametrize("key", ["include", "exclude"])
@pytest.mark.parametrize("glob", ["**/*[./]py", "**/__pycache_[_/]/**"])
def test_slash_class_in_config_is_identity_invalid(tmp_path: Path, key: str, glob: str):
    toml = f'[lokstep]\napp_id = "{DEFAULT_APP_ID}"\n[integrity]\n{key} = ["media/**", "{glob}"]\n'
    with pytest.raises(ValidationFailure) as info:
        load_config(write_toml(tmp_path / "l.toml", toml))
    assert info.value.code is ErrorCode.BUILD_IDENTITY_INVALID
    assert glob in info.value.detail


@pytest.mark.parametrize("key", ["include", "exclude"])
@pytest.mark.parametrize("glob", ["**/*[./]py", "**/*[./]pyc", "**/__pycache_[_/]/**"])
def test_slash_class_refuses_to_hash_and_verify(tree: IntegrityConfig, key: str, glob: str):
    manifest = signed(tree)
    config = make_config(tree.root, **{key: [*getattr(tree, key), glob]})
    with pytest.raises(HashError) as info:
        hash_tree(config)
    assert glob in str(info.value)
    manifest[key] = [*manifest[key], glob]
    with pytest.raises(ValidationFailure) as failure:
        verify_tree(tree, manifest)
    assert failure.value.code is ErrorCode.CHECKSUM_MANIFEST_INVALID
    assert glob in failure.value.detail


# --- R36: no exclude may leave build-time code unhashed ----------------------------------------


def test_r36_a_subtree_exclude_over_a_package_refuses_to_hash(tree: IntegrityConfig):
    (tree.root / "core/__init__.py").write_text("")
    config = make_config(tree.root, exclude=["media/**", "core/**"])
    with pytest.raises(HashError) as info:
        hash_tree(config)
    assert "core/**" in str(info.value) and "core/__init__.py" in str(info.value)


def test_r36_a_subtree_exclude_over_data_passes(tree: IntegrityConfig):
    (tree.root / "media/photos").mkdir(parents=True)
    (tree.root / "media/photos/a.jpg").write_bytes(b"jpg")
    (tree.root / "media/notes.txt").write_text("notes")
    files = hash_tree(make_config(tree.root, exclude=["media/**"]))
    assert not any(key.startswith("media/") for key in files)


@pytest.mark.parametrize(
    "stray", ["media/x.py", "media/a/b/x.pyc", "media/ext.so", "media/libfoo.so.1.2", "media/h.pth"]
)
def test_r36_a_stray_code_file_in_a_data_subtree_refuses_to_hash(tree: IntegrityConfig, stray):
    path = tree.root / stray
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"x")
    with pytest.raises(HashError) as info:
        hash_tree(make_config(tree.root, exclude=["media/**"]))
    assert stray in str(info.value) and "media/**" in str(info.value)


def test_r36_hidden_directories_are_not_importable_from_the_root(tree: IntegrityConfig):
    (tree.root / ".venv/lib").mkdir(parents=True)
    (tree.root / ".venv/lib/x.py").write_text("x")
    hash_tree(make_config(tree.root, exclude=["media/**", ".venv/**"]))


def test_r36_a_site_packages_exclude_over_a_package_refuses_to_hash(tree: IntegrityConfig):
    purelib = tree.root.parent / "site-packages"
    (purelib / "vendored").mkdir(parents=True)
    (purelib / "vendored/__init__.py").write_text("")
    config = make_config(
        tree.root, protect_site_packages=True, exclude=["media/**", "@site-packages/vendored/**"]
    )
    with pytest.raises(HashError, match="@site-packages/vendored/__init__.py"):
        hash_tree(config)


def test_r36_an_excluded_in_root_venv_is_hashed_under_its_site_prefix(tmp_path: Path):
    root = tmp_path / "app"
    purelib = root / "venv/lib/python3.11/site-packages"
    (purelib / "lokstep_runtime").mkdir(parents=True)
    (purelib / "lokstep_runtime/__init__.py").write_text("rt")
    (root / "venv/bin").mkdir(parents=True)
    (root / "main.py").write_text("x")
    config = make_config(
        root, purelib=purelib, platlib=purelib, protect_site_packages=True, exclude=["venv/**"]
    )
    files = hash_tree(config)
    assert "@site-packages/lokstep_runtime/__init__.py" in files and "main.py" in files


def test_r36_files_outside_the_includes_are_not_its_business(tree: IntegrityConfig):
    (tree.root / "media/x.py").write_text("x")
    config = make_config(tree.root, include=["core/**"], exclude=["media/**"])
    assert "core/views.py" in hash_tree(config)


# --- performance -----------------------------------------------------------------------------


@pytest.mark.slow
def test_large_tree_under_5s(tmp_path: Path):
    root = tmp_path / "app"
    purelib = tmp_path / "site-packages"
    for index in range(20_000):
        directory = purelib / f"pkg{index % 400}" / f"sub{index % 7}"
        directory.mkdir(parents=True, exist_ok=True)
        (directory / f"m{index}.py").write_bytes(b"x = %d\n" % index)
    (purelib / "lokstep_runtime").mkdir()
    (purelib / "lokstep_runtime/__init__.py").write_text("rt")
    root.mkdir()
    (root / "main.py").write_text("x")
    config = make_config(root, purelib=purelib, platlib=purelib, protect_site_packages=True)
    started = time.monotonic()
    manifest = signed(config)
    verify_tree(config, manifest)
    elapsed = time.monotonic() - started
    assert len(manifest["files"]) == 20_002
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
    config = IntegrityConfig(
        **{**config.__dict__, "purelib": tree.purelib, "platlib": tree.purelib}
    )
    monkeypatch.setattr(
        "lokstep_runtime.integrity.config.resolve_site_dirs",
        lambda _config: {"@site-packages/": tree.purelib},
    )
    monkeypatch.setattr(_testing, "ALLOW_KEYRING_OVERRIDE", True)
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
        "lokstep_runtime.integrity.config.resolve_site_dirs",
        lambda _config: {"@site-packages/": tree.purelib},
    )
    assert main(["hash", "--config", str(config_path)]) == 0
    out = capfdbinary.readouterr().out
    document = json.loads(out)
    assert out == canonicalize(document)
    assert list(document) == ["algorithm", "exclude", "files", "include", "root"]
    assert document["algorithm"] == "sha256"
    assert document["root"] == str(tree.root)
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


def test_cli_ignores_keyring_override_without_the_in_process_flag(cli_env, monkeypatch, capsys):
    config_path, manifests = cli_env
    monkeypatch.setattr(_testing, "ALLOW_KEYRING_OVERRIDE", False)
    monkeypatch.setenv("PYTEST_CURRENT_TEST", "forged")
    monkeypatch.setenv("LOKSTEP_DEV_MODE", "1")
    status = main(
        ["verify", "--dir", str(manifests), "--config", str(config_path), "--offline-integrity"]
    )
    assert status == 4  # the production keyring does not know the test root
    assert "Traceback" not in capsys.readouterr().err


def test_allow_keyring_override_context_manager_restores_flag():
    assert _testing.ALLOW_KEYRING_OVERRIDE is False
    with _testing.allow_keyring_override():
        assert _testing.ALLOW_KEYRING_OVERRIDE is True
    assert _testing.ALLOW_KEYRING_OVERRIDE is False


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


def test_nfc_collision_via_fake_directory_listing(tree: IntegrityConfig, monkeypatch):
    from lokstep_runtime.integrity import _walk

    class Entry:
        def __init__(self, name):
            self.name, self.path = name, str(tree.root / name)

        def is_symlink(self):
            return False

        def is_dir(self, follow_symlinks=True):
            return False

        def is_file(self, follow_symlinks=True):
            return True

    class Scan:
        def __enter__(self):
            return iter([Entry("caf\u00e9.txt"), Entry("cafe\u0301.txt")])

        def __exit__(self, *exc):
            return False

    real_scandir = os.scandir
    monkeypatch.setattr(
        _walk.os,
        "scandir",
        lambda path: Scan() if str(path) == str(tree.root) else real_scandir(path),
    )
    with pytest.raises(HashError, match="NFC"):
        hash_tree(tree)
    assert code_of(tree, signed_without_scan(tree)) is ErrorCode.UNEXPECTED_PROTECTED_FILE


def signed_without_scan(config: IntegrityConfig) -> dict:
    return {"include": ["**/*"], "exclude": [], "files": {}}
