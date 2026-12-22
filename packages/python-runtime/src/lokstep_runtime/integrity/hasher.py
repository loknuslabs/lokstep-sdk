"""Hash the protected tree (CI side): ``lokstep-runtime hash``."""

from __future__ import annotations

import os
import posixpath
import re
import sys
from pathlib import Path

from lokstep_runtime.integrity import config as _config
from lokstep_runtime.integrity._glob import (
    IMPORTABLE_SUFFIXES,
    check_excludes,
    glob_to_regex_checked,
)
from lokstep_runtime.integrity._walk import (
    PYC_HINT,
    TreeError,
    compile_matcher,
    digest_entry,
    is_sourceless_pyc,
    split_globs,
    walk_tree,
)
from lokstep_runtime.integrity.config import (
    RUNTIME_PACKAGE,
    SITE_PACKAGES_PREFIX,
    IntegrityConfig,
    effective_globs,
)
from lokstep_runtime.manifest._encoding import safe_repr

__all__ = ["HashError", "build_checksum_document", "hash_tree", "protected_entries"]


class HashError(Exception):
    """The tree cannot be hashed completely. CI must fail rather than skip a file."""


_VERSIONED_SO = re.compile(r"\.so(?:\.[0-9]+)+\Z")


def is_importable_key(key: str, prefix: str) -> bool:
    """
    Whether ``key`` names a file Python could import or execute (ruling R36): ``*.py``,
    ``*.pyc``, ``*.pyd``, ``*.so`` (tagged or versioned, ``libx.so.1``) or ``*.pth``. A path
    through a directory whose name starts with ``.`` is not importable as a module name; a
    hidden file is not either, except a ``.pth`` in a site directory (``site`` reads those before
    Python 3.13).
    """
    parts = key[len(prefix) :].split("/")
    if any(part.startswith(".") for part in parts[:-1]):
        return False
    name = parts[-1]
    if name.startswith("."):
        return bool(prefix) and name.endswith(".pth")
    return name.endswith(IMPORTABLE_SUFFIXES) or _VERSIONED_SO.search(name) is not None


class _CodeAudit:
    """
    Ruling R36, at hash time: no exclude or prune may leave build-time code unhashed. Excluded
    files are checked by name; a pruned subtree is walked (not hashed) for importable files the
    includes would have covered. Raises ``HashError`` naming the file and the glob.
    """

    def __init__(
        self,
        prefix: str,
        include: list[str],
        exclude: list[str],
        skip_real: set[str] | frozenset[str] = frozenset(),
    ):
        self.prefix = prefix
        self.skip_real = skip_real
        self.include_only = compile_matcher(include, [])
        self.exclude = [
            (glob, re.compile(glob_to_regex_checked(glob), re.DOTALL)) for glob in exclude
        ]
        self.prunes = [
            (glob, re.compile(glob_to_regex_checked(glob[:-3]), re.DOTALL))
            for glob in exclude
            if glob.endswith("/**") and len(glob) > 3
        ]

    def _refuse(self, key: str, glob: str) -> HashError:
        package = posixpath.basename(key) == "__init__.py"
        what = f"package {safe_repr(posixpath.dirname(key))}" if package else "importable file"
        return HashError(
            f"exclude {safe_repr(glob)} leaves the {what} {safe_repr(key)} unhashed (ruling R36): "
            "exclude only directories that hold no code at build time, or protect the code"
        )

    def excluded_file(self, key: str) -> None:
        if self.include_only.covers(key) and is_importable_key(key, self.prefix):
            glob = next((g for g, rx in self.exclude if rx.fullmatch(key)), "<exclude>")
            raise self._refuse(key, glob)

    def pruned_directory(self, key: str, path: str) -> None:
        glob = next((g for g, rx in self.prunes if rx.fullmatch(key)), "<exclude>")
        # The site directories of an in-root venv are hashed under their own prefix: skip them.
        children = walk_tree(
            Path(path), key + "/", self.include_only, self.skip_real, check_keys=False
        )
        for child, _ in children:
            if is_importable_key(child, self.prefix):
                raise self._refuse(child, glob)


def protected_entries(
    config: IntegrityConfig,
    include: list[str],
    exclude: list[str],
    *,
    audit_code: bool = False,
) -> dict[str, str]:
    """
    ``{key: filesystem path}`` of everything the globs protect. Raises ``TreeError`` for an
    unlistable directory, an unkeyable name or a sourceless ``.pyc``, and ``GlobError`` for a
    glob that does not compile or an exclude that targets importable files (``UnsafeExcludeError``,
    ruling R35). ``audit_code`` (hash time) also refuses, with ``HashError``, any exclude or
    prune that leaves an importable file unhashed (ruling R36).
    """
    check_excludes(exclude)
    includes, excludes = split_globs(include), split_globs(exclude)
    root = os.fspath(config.root)
    site_dirs = _config.resolve_site_dirs(config)
    entries: dict[str, str] = {}

    def add(items) -> None:
        for key, path in items:
            if is_sourceless_pyc(key):
                raise TreeError(key, f"sourceless bytecode ({PYC_HINT})", unexpected=True)
            if key in entries:
                raise TreeError(
                    key, "two files share this name after NFC normalization", unexpected=True
                )
            entries[key] = path

    root_real = os.path.realpath(root).rstrip("/") + "/"
    # A venv under the root is keyed by its site prefix only, never twice.
    skip = {
        real
        for real in (os.path.realpath(directory) for directory in site_dirs.values())
        if real.startswith(root_real)
    }
    if includes[""]:
        if not os.path.isdir(root):
            raise TreeError("<root>", f"{safe_repr(root)} is not a directory")
        audit = _CodeAudit("", includes[""], excludes[""], skip) if audit_code else None
        matcher = compile_matcher(includes[""], excludes[""])
        add(walk_tree(Path(root), "", matcher, skip, audit=audit))
    for prefix, directory in site_dirs.items():
        if includes[prefix] and os.path.isdir(directory):
            matcher = compile_matcher(includes[prefix], excludes[prefix])
            audit = _CodeAudit(prefix, includes[prefix], excludes[prefix]) if audit_code else None
            add(walk_tree(directory, prefix, matcher, audit=audit))
    return entries


def hash_tree(config: IntegrityConfig) -> dict[str, str]:
    """
    ``{path: sha256 hex | "link:<target>"}`` for the protected tree, keys sorted. Paths are
    NFC-normalized POSIX paths relative to ``config.root`` (``@site-packages/...`` and
    ``@platlib/...`` for the interpreter's library directories). Symlinks are recorded, never
    followed. Unreadable files, sourceless ``.pyc`` files and a missing ``lokstep_runtime``
    install (wrong interpreter) raise ``HashError``, and so does an interpreter whose
    ``sys.platlibdir`` is not ``config.platlibdir`` (the value startup will require).
    """
    if sys.platlibdir != config.platlibdir:
        # Startup refuses an interpreter whose platlibdir differs from lokstep.toml's (R53): say so
        # here, where the image is built, instead of at the customer's first start.
        raise HashError(
            f"this interpreter's sys.platlibdir is {safe_repr(sys.platlibdir)}, but lokstep.toml "
            f"expects {safe_repr(config.platlibdir)}: set [integrity] platlibdir = "
            f"{safe_repr(sys.platlibdir)} (and never set PYTHONPLATLIBDIR)"
        )
    include, exclude = effective_globs(config)
    try:
        entries = protected_entries(config, include, exclude, audit_code=True)
    except HashError:
        raise
    except (TreeError, ValueError, re.error) as error:
        raise HashError(f"cannot hash {error}") from None
    runtime_prefix = f"{SITE_PACKAGES_PREFIX}{RUNTIME_PACKAGE}/"
    if not any(key.startswith(runtime_prefix) for key in entries):
        raise HashError(
            f"no {runtime_prefix}* files found in "
            f"{safe_repr(os.fspath(_config.resolve_site_dirs(config)[SITE_PACKAGES_PREFIX]))}: "
            "wrong interpreter, or lokstep-runtime is not installed in this image"
        )
    files: dict[str, str] = {}
    for key in sorted(entries):
        try:
            files[key] = digest_entry(entries[key])
        except OSError as error:
            raise HashError(f"cannot read {safe_repr(key)} ({error.strerror or error})") from None
    return files


def build_checksum_document(config: IntegrityConfig) -> dict:
    """
    What ``hash`` prints (before canonicalization) and ``finalize`` turns into ``checksums.json``.
    ``root`` is ``lokstep.toml``'s, so the manifest names the root the startup verifier checks.
    """
    include, exclude = effective_globs(config)
    return {
        "algorithm": "sha256",
        "root": os.fspath(config.root),
        "include": include,
        "exclude": exclude,
        "files": hash_tree(config),
    }
