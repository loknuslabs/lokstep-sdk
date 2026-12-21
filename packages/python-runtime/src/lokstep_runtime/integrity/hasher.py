"""Hash the protected tree (CI side): ``lokstep-runtime hash``."""

from __future__ import annotations

import os
from pathlib import Path

from lokstep_runtime.integrity._walk import (
    TreeError,
    compile_matcher,
    digest_entry,
    split_globs,
    walk_tree,
)
from lokstep_runtime.integrity.config import (
    SITE_PACKAGES_PREFIX,
    IntegrityConfig,
    effective_globs,
    resolve_purelib,
)
from lokstep_runtime.manifest._encoding import safe_repr

__all__ = ["HashError", "build_checksum_document", "hash_tree", "protected_entries"]


class HashError(Exception):
    """The tree cannot be hashed completely. CI must fail rather than skip a file."""


def protected_entries(
    config: IntegrityConfig, include: list[str], exclude: list[str]
) -> dict[str, str]:
    """``{key: filesystem path}`` of everything the globs protect. Raises ``TreeError``."""
    root_include, site_include = split_globs(include)
    root_exclude, site_exclude = split_globs(exclude)
    root = os.fspath(config.root)
    entries: dict[str, str] = {}

    def add(items) -> None:
        for key, path in items:
            if key in entries:
                raise TreeError(key, "two files share this name after NFC normalization")
            entries[key] = path

    purelib = resolve_purelib(config)
    purelib_real = os.path.realpath(purelib)
    root_real = os.path.realpath(root)
    # When the venv lives under the root, its files are keyed @site-packages/ only.
    skip = purelib_real if purelib_real.startswith(root_real.rstrip("/") + "/") else None

    if root_include and os.path.isdir(root):
        add(walk_tree(Path(root), "", compile_matcher(root_include, root_exclude), skip))
    elif root_include:
        raise TreeError("<root>", f"{safe_repr(root)} is not a directory")
    if site_include and os.path.isdir(purelib):
        matcher = compile_matcher(site_include, site_exclude)
        add(walk_tree(purelib, SITE_PACKAGES_PREFIX, matcher))
    return entries


def hash_tree(config: IntegrityConfig) -> dict[str, str]:
    """
    ``{path: sha256 hex | "link:<target>"}`` for the protected tree, keys sorted. Paths are
    NFC-normalized POSIX paths relative to ``config.root`` (``@site-packages/...`` for
    site-packages). Symlinks are recorded, never followed. Unreadable files raise ``HashError``.
    """
    include, exclude = effective_globs(config)
    try:
        entries = protected_entries(config, include, exclude)
    except TreeError as error:
        raise HashError(f"cannot hash {error}") from None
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
