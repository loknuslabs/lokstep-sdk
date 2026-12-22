"""Shared tree walking, glob matching and digests for the hasher and the verifier."""

from __future__ import annotations

import hashlib
import os
import posixpath
import re
import unicodedata
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from lokstep_runtime.integrity._glob import glob_to_regex, glob_to_regex_checked
from lokstep_runtime.integrity.config import SITE_PREFIXES

CHUNK_SIZE = 1024 * 1024

__all__ = [
    "CHUNK_SIZE",
    "Matcher",
    "TreeError",
    "WalkAudit",
    "compile_matcher",
    "digest_entry",
    "PYC_HINT",
    "glob_to_regex",
    "is_sourceless_pyc",
    "split_globs",
    "walk_tree",
]


class TreeError(Exception):
    """A directory could not be listed, or an entry cannot be keyed. ``key`` names it."""

    def __init__(self, key: str, reason: str, *, unexpected: bool = False):
        super().__init__(f"{key}: {reason}")
        self.key = key
        self.reason = reason
        # True: the entry must not be there (bad name, sourceless bytecode), not an I/O problem.
        self.unexpected = unexpected


# --- globs ---------------------------------------------------------------------------------


def split_globs(globs: Iterable[str]) -> dict[str, list[str]]:
    """Globs by key prefix: ``""`` for the root, else one of ``SITE_PREFIXES``."""
    groups: dict[str, list[str]] = {"": [], **{prefix: [] for prefix in SITE_PREFIXES}}
    for glob in globs:
        prefix = next((p for p in SITE_PREFIXES if glob.startswith(p)), "")
        groups[prefix].append(glob)
    return groups


@dataclass(frozen=True)
class Matcher:
    include: re.Pattern[str] | None
    exclude: re.Pattern[str] | None
    prune: re.Pattern[str] | None

    def covers(self, key: str) -> bool:
        if self.include is None or not self.include.fullmatch(key):
            return False
        return not (self.exclude and self.exclude.fullmatch(key))

    def prunes(self, directory_key: str) -> bool:
        """True when an exclude glob ``<prefix>/**`` removes everything below this directory."""
        return bool(self.prune and self.prune.fullmatch(directory_key))


def _alternation(globs: list[str]) -> re.Pattern[str] | None:
    if not globs:
        return None
    return re.compile("|".join(f"(?:{glob_to_regex_checked(glob)})" for glob in globs), re.DOTALL)


def compile_matcher(include: list[str], exclude: list[str]) -> Matcher:
    prefixes = [glob[:-3] for glob in exclude if glob.endswith("/**") and len(glob) > 3]
    return Matcher(_alternation(include), _alternation(exclude), _alternation(prefixes))


# --- walking -------------------------------------------------------------------------------


PYC_HINT = (
    "bytecode must live in __pycache__ and be in the signed manifest; images must precompile "
    "(python -m compileall -q) and set PYTHONDONTWRITEBYTECODE=1"
)


def is_sourceless_pyc(key: str) -> bool:
    """A ``.pyc`` outside ``__pycache__``: CPython imports it without any source (shadowing)."""
    return key.endswith(".pyc") and posixpath.basename(posixpath.dirname(key)) != "__pycache__"


def _key_for(prefix: str, relative: str) -> str:
    return unicodedata.normalize("NFC", prefix + relative)


def _check_key(key: str) -> None:
    """Protected keys must be JSON-safe and backslash-free (the backend refuses anything else)."""
    try:
        key.encode("utf-8")
    except UnicodeEncodeError:
        raise TreeError(ascii(key), "name is not valid UTF-8", unexpected=True) from None
    if "\\" in key:
        raise TreeError(key, "name contains a backslash", unexpected=True)


class WalkAudit(Protocol):
    """What the hasher's ruling-R36 check sees of the parts of a tree the globs leave out."""

    def excluded_file(self, key: str) -> None: ...

    def pruned_directory(self, key: str, path: str) -> None: ...


def walk_tree(
    base: Path,
    prefix: str,
    matcher: Matcher,
    skip_real: set[str] | frozenset[str] = frozenset(),
    *,
    audit: WalkAudit | None = None,
    check_keys: bool = True,
) -> Iterator[tuple[str, str]]:
    """
    Yield ``(key, filesystem path)`` for every protected regular file or symlink under ``base``,
    in directory order. Symlinks are never followed, special files (fifos, sockets) are skipped.
    ``skip_real`` holds directories (real paths) the walk must not enter. An unlistable directory
    raises ``TreeError``; one that vanished mid-walk is skipped. ``audit`` (hash time only) is
    told about every file the globs do not cover and every directory an ``X/**`` exclude prunes.
    ``check_keys=False`` skips the key-safety check (for walks that only look at names).
    """
    stack = [(os.fspath(base), "")]
    while stack:
        directory, relative = stack.pop()
        if skip_real and os.path.realpath(directory) in skip_real:
            continue
        try:
            with os.scandir(directory) as scan:
                entries = sorted(scan, key=lambda entry: entry.name)
        except FileNotFoundError:
            continue
        except OSError as error:
            where = _key_for(prefix, relative.rstrip("/")) or prefix.rstrip("/") or "<root>"
            raise TreeError(
                ascii(where), f"cannot list directory ({error.strerror or error})"
            ) from None
        subdirectories = []
        for entry in entries:
            name = entry.name
            child = relative + name
            try:
                if entry.is_symlink():
                    is_dir, is_file = False, True
                else:
                    is_dir = entry.is_dir(follow_symlinks=False)
                    is_file = entry.is_file(follow_symlinks=False)
            except OSError as error:
                raise TreeError(
                    ascii(_key_for(prefix, child)),
                    f"cannot inspect entry ({error.strerror or error})",
                ) from None
            if is_dir:
                key = _key_for(prefix, child)
                if not matcher.prunes(key):
                    subdirectories.append((entry.path, child + "/"))
                elif audit is not None:
                    audit.pruned_directory(key, entry.path)
            elif is_file:
                key = _key_for(prefix, child)
                if matcher.covers(key):
                    if check_keys:
                        _check_key(key)
                    yield key, entry.path
                elif audit is not None:
                    audit.excluded_file(key)
        stack.extend(reversed(subdirectories))


def digest_entry(path: str) -> str:
    """``link:<target>`` for a symlink, else the SHA-256 hex of the raw bytes. May raise OSError."""
    if os.path.islink(path):
        return "link:" + os.readlink(path)
    digest = hashlib.sha256()
    with open(path, "rb", buffering=0) as handle:
        while chunk := handle.read(CHUNK_SIZE):
            digest.update(chunk)
    return digest.hexdigest()
