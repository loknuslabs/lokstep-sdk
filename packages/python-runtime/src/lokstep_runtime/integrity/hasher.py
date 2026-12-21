"""Hash the protected tree (CI side): ``lokstep-runtime hash``."""

from __future__ import annotations

import os
from pathlib import Path

from lokstep_runtime.integrity import config as _config
from lokstep_runtime.integrity._glob import check_excludes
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


def protected_entries(
    config: IntegrityConfig, include: list[str], exclude: list[str]
) -> dict[str, str]:
    """
    ``{key: filesystem path}`` of everything the globs protect. Raises ``TreeError`` for an
    unlistable directory, an unkeyable name or a sourceless ``.pyc``, and ``GlobError`` for a
    glob that does not compile or an exclude that targets importable files (``UnsafeExcludeError``,
    ruling R35).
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
        add(walk_tree(Path(root), "", compile_matcher(includes[""], excludes[""]), skip))
    for prefix, directory in site_dirs.items():
        if includes[prefix] and os.path.isdir(directory):
            matcher = compile_matcher(includes[prefix], excludes[prefix])
            add(walk_tree(directory, prefix, matcher))
    return entries


def hash_tree(config: IntegrityConfig) -> dict[str, str]:
    """
    ``{path: sha256 hex | "link:<target>"}`` for the protected tree, keys sorted. Paths are
    NFC-normalized POSIX paths relative to ``config.root`` (``@site-packages/...`` and
    ``@platlib/...`` for the interpreter's library directories). Symlinks are recorded, never
    followed. Unreadable files, sourceless ``.pyc`` files and a missing ``lokstep_runtime``
    install (wrong interpreter) raise ``HashError``.
    """
    include, exclude = effective_globs(config)
    try:
        entries = protected_entries(config, include, exclude)
    except (TreeError, ValueError) as error:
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
    """The body CI sends to ``finalize`` (and ``hash`` prints), before canonicalization."""
    include, exclude = effective_globs(config)
    return {
        "algorithm": "sha256",
        "include": include,
        "exclude": exclude,
        "files": hash_tree(config),
    }
