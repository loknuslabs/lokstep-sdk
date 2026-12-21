"""Shared tree walking, glob matching and digests for the hasher and the verifier."""

from __future__ import annotations

import hashlib
import os
import re
import unicodedata
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path

from lokstep_runtime.integrity.config import SITE_PACKAGES_PREFIX

CHUNK_SIZE = 1024 * 1024

__all__ = [
    "CHUNK_SIZE",
    "Matcher",
    "TreeError",
    "compile_matcher",
    "digest_entry",
    "glob_to_regex",
    "split_globs",
    "walk_tree",
]


class TreeError(Exception):
    """A directory could not be listed, or an entry cannot be keyed. ``key`` names it."""

    def __init__(self, key: str, reason: str, *, bad_name: bool = False):
        super().__init__(f"{key}: {reason}")
        self.key = key
        self.reason = reason
        self.bad_name = bad_name


# --- globs ---------------------------------------------------------------------------------


def glob_to_regex(glob: str) -> str:
    """
    Translate a manifest glob to a regex (use with ``re.fullmatch`` and ``re.DOTALL``).

    ``*`` and ``?`` never cross ``/``. ``**`` as a whole path segment matches any depth: ``**/``
    matches zero or more directories, a trailing ``/**`` matches everything below. ``**`` inside
    a segment acts as ``*``. ``[abc]``/``[!abc]`` are character classes.
    """
    out: list[str] = []
    i, n = 0, len(glob)
    while i < n:
        char = glob[i]
        if char == "*":
            j = i
            while j < n and glob[j] == "*":
                j += 1
            segment_start = i == 0 or glob[i - 1] == "/"
            if j - i >= 2 and segment_start and j < n and glob[j] == "/":
                out.append("(?:.*/)?")
                i = j + 1
                continue
            if j - i >= 2 and segment_start and j == n:
                out.append(".+")
            else:
                out.append("[^/]*")
            i = j
        elif char == "?":
            out.append("[^/]")
            i += 1
        elif char == "[":
            close = glob.find("]", i + 2)
            if close == -1:
                out.append(re.escape(char))
                i += 1
                continue
            body = glob[i + 1 : close]
            negate = body[0] in "!^"
            if negate:
                body = body[1:]
            body = body.replace("\\", "\\\\").replace("[", "\\[")
            out.append(f"[^/{body}]" if negate else f"[{body}]")
            i = close + 1
        else:
            out.append(re.escape(char))
            i += 1
    return "".join(out)


def split_globs(globs: Iterable[str]) -> tuple[list[str], list[str]]:
    """``(root globs, @site-packages/ globs)``."""
    root, site = [], []
    for glob in globs:
        (site if glob.startswith(SITE_PACKAGES_PREFIX) else root).append(glob)
    return root, site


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
    return re.compile("|".join(f"(?:{glob_to_regex(glob)})" for glob in globs), re.DOTALL)


def compile_matcher(include: list[str], exclude: list[str]) -> Matcher:
    prefixes = [glob[:-3] for glob in exclude if glob.endswith("/**") and len(glob) > 3]
    return Matcher(_alternation(include), _alternation(exclude), _alternation(prefixes))


# --- walking -------------------------------------------------------------------------------


def _key_for(prefix: str, relative: str) -> str:
    return unicodedata.normalize("NFC", prefix + relative)


def _check_key(key: str) -> None:
    """Protected keys must be JSON-safe and backslash-free (the backend refuses anything else)."""
    try:
        key.encode("utf-8")
    except UnicodeEncodeError:
        raise TreeError(ascii(key), "name is not valid UTF-8", bad_name=True) from None
    if "\\" in key:
        raise TreeError(key, "name contains a backslash", bad_name=True)


def walk_tree(
    base: Path,
    prefix: str,
    matcher: Matcher,
    skip_real: str | None = None,
) -> Iterator[tuple[str, str]]:
    """
    Yield ``(key, filesystem path)`` for every protected regular file or symlink under ``base``,
    in directory order. Symlinks are never followed, special files (fifos, sockets) are skipped.
    ``skip_real`` is a directory (real path) the walk must not enter. An unlistable directory
    raises ``TreeError``; one that vanished mid-walk is skipped.
    """
    stack = [(os.fspath(base), "")]
    while stack:
        directory, relative = stack.pop()
        if skip_real is not None and os.path.realpath(directory) == skip_real:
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
            except OSError:
                continue
            if is_dir:
                key = _key_for(prefix, child)
                if not matcher.prunes(key):
                    subdirectories.append((entry.path, child + "/"))
            elif is_file:
                key = _key_for(prefix, child)
                if matcher.covers(key):
                    _check_key(key)
                    yield key, entry.path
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
