"""Glob translation shared by config validation, the hasher and the verifier."""

from __future__ import annotations

import re

__all__ = [
    "GlobError",
    "UnsafeExcludeError",
    "check_excludes",
    "glob_to_regex",
    "glob_to_regex_checked",
    "unsafe_exclude_reason",
]


class GlobError(ValueError):
    """A glob that is not a valid pattern (for example ``[z-a]``)."""


def glob_to_regex(glob: str) -> str:
    """
    Translate a manifest glob to a regex (use with ``re.fullmatch`` and ``re.DOTALL``).

    ``*`` and ``?`` never cross ``/``. ``**`` as a whole path segment matches any depth: ``**/``
    matches zero or more directories, a trailing ``/**`` matches everything below. ``**`` inside
    a segment acts as ``*``. ``[abc]``/``[!abc]`` are character classes; a ``[`` with no
    closing ``]`` is a literal. A class may not contain ``/`` (``GlobError``): it would otherwise
    span two path segments as one class, so ``*[./]py`` would mean ``*.py`` to the regex while a
    per-segment reading saw two segments (fix round 1 of Task 17).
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
            if "/" in body:
                raise GlobError(
                    f"invalid glob {glob[:80]!r}: a character class may not contain '/'"
                )
            negate = body[0] in "!^"
            if negate:
                body = body[1:]
            body = body.replace("\\", "\\\\").replace("[", "\\[")
            # A class never matches "/", so it cannot cross a directory boundary.
            out.append(f"[^/{body}]" if negate else f"(?!/)[{body}]")
            i = close + 1
        else:
            out.append(re.escape(char))
            i += 1
    return "".join(out)


def glob_to_regex_checked(glob: str) -> str:
    """``glob_to_regex``, raising ``GlobError`` when the result does not compile."""
    pattern = glob_to_regex(glob)
    try:
        re.compile(pattern)
    except re.error as error:
        raise GlobError(f"invalid glob {glob[:80]!r}: {error}") from None
    return pattern


# --- ruling R35: excludes may not target importable files or bytecode caches ----------------

# What Python imports or executes from a directory it searches. ``.so`` covers tagged extension
# modules (``x.cpython-312-x86_64-linux-gnu.so``, ``x.abi3.so``) and ``.pyc`` tagged bytecode.
IMPORTABLE_SUFFIXES = (".py", ".pyc", ".pyd", ".so", ".pth")
BYTECODE_CACHE = "__pycache__"
# Key prefixes of the interpreter library directories (``config.SITE_PREFIXES``, repeated here
# because ``config`` imports this module).
_SITE_PREFIXES = ("@site-packages/", "@platlib/")
# Every ASCII character but NUL and "/": names may hold control characters too.
_ASCII = [chr(code) for code in range(0x01, 0x80) if chr(code) != "/"]


def _alphabet(segment: str) -> list[str]:
    """
    Representative characters for deciding a segment exactly (ruling R37). Besides ASCII, every
    character of the segment and its successor: a positive class always matches one of its own
    characters, and the smallest character a negated class or range leaves out is NUL+1 or the
    successor of one of its characters. So non-ASCII stems (PEP 3131: ``é*`` matches ``éx.py``)
    are represented without enumerating Unicode.
    """
    extra = set()
    for char in segment:
        extra.add(char)
        if ord(char) < 0x10FFFF:
            extra.add(chr(ord(char) + 1))
    extra.discard("/")
    return sorted(set(_ASCII) | extra)


def _segment_tokens(segment: str) -> list[tuple[str, object]]:
    """One path segment of a glob as tokens: ("*",), ("?",), ("lit", char), ("set", regex)."""
    tokens: list[tuple[str, object]] = []
    i, n = 0, len(segment)
    while i < n:
        char = segment[i]
        if char == "*":
            while i < n and segment[i] == "*":
                i += 1
            tokens.append(("*", None))  # within one segment, ``**`` acts as ``*``
            continue
        if char == "?":
            tokens.append(("?", None))
        elif char == "[" and segment.find("]", i + 2) != -1:
            close = segment.find("]", i + 2)
            tokens.append(("set", re.compile(glob_to_regex(segment[i : close + 1]), re.DOTALL)))
            i = close + 1
            continue
        else:
            tokens.append(("lit", char))
        i += 1
    return tokens


def _accepts(token: tuple[str, object], char: str) -> bool:
    kind, value = token
    if char == "/":
        return False
    if kind in ("*", "?"):
        return True
    if kind == "lit":
        return value == char
    return bool(value.fullmatch(char))  # type: ignore[union-attr]


def _closure(tokens: list[tuple[str, object]], states: set[int]) -> set[int]:
    """Add the states reachable by letting ``*`` match nothing."""
    pending, seen = list(states), set(states)
    while pending:
        state = pending.pop()
        if state < len(tokens) and tokens[state][0] == "*" and state + 1 not in seen:
            seen.add(state + 1)
            pending.append(state + 1)
    return seen


def _step(tokens: list[tuple[str, object]], states: set[int], chars: list[str]) -> set[int]:
    """The states after consuming one character chosen from ``chars``."""
    out: set[int] = set()
    for state in states:
        if state == len(tokens):
            continue
        if any(_accepts(tokens[state], char) for char in chars):
            out.add(state if tokens[state][0] == "*" else state + 1)
    return _closure(tokens, out)


def _segment_can_match(segment: str, suffix: str, *, hidden_ok: bool) -> bool:
    """
    Whether the glob segment matches some name ``<stem><suffix>`` with a non-empty stem (any
    characters other than NUL and ``/``). With ``hidden_ok`` false a stem starting with ``.``
    does not count. Exact for the glob language of ``glob_to_regex``: a small NFA run over "any
    stem" (a fixpoint over the representative ``_alphabet``) and then over ``suffix`` character
    by character.
    """
    tokens = _segment_tokens(segment)
    alphabet = _alphabet(segment)
    first = alphabet if hidden_ok else [char for char in alphabet if char != "."]
    states = _step(tokens, _closure(tokens, {0}), first)
    reachable = set(states)
    while states:
        states = _step(tokens, states, alphabet) - reachable
        reachable |= states
    states = reachable
    for char in suffix:
        states = _step(tokens, states, [char])
    return len(tokens) in states


def _segment_matches(segment: str, name: str) -> bool:
    return re.fullmatch(glob_to_regex(segment), name, re.DOTALL) is not None


def _pure_wildcard(segment: str) -> bool:
    return segment != "" and set(segment) == {"*"}


def unsafe_exclude_reason(glob: str) -> str | None:
    """
    Why ``glob`` may not be an exclude (ruling R35), or None when it may.

    An exclude must never leave importable code unverified. Refused:

    * a glob with a segment (other than a bare ``*``/``**``) that matches ``__pycache__``: the
      bytecode cache next to a verified ``.py`` would go unchecked;
    * a glob whose final segment can match a file name ending ``.py``, ``.pyc``, ``.pyd``,
      ``.so`` or ``.pth`` (``**/*.pyc``, ``core/secret_*.py``, ``*.so``, ``foo.pth``, ``*``).
      Under the app root a name starting with ``.`` is ignored (it cannot be imported as a
      module, so ``.env*`` stays allowed); under ``@site-packages/``/``@platlib/`` it counts
      (``site`` processes hidden ``.pth`` files before Python 3.13);
    * a whole-tree exclude (``**``, ``*/**``, ``@site-packages/**``), or a subtree exclude whose
      directory can be a bytecode cache (``core/*/**``, ``core/**/**``).

    A directory-subtree exclude ending ``/**`` whose directory part names at least one
    directory (``media/**``, ``**/node_modules/**``) is allowed: code under it is unprotected,
    and ruling R28 refuses to import from such a directory.

    "Can match" is decided exactly for the glob language (see ``_segment_can_match``), over all
    names, non-ASCII included (ruling R37). Matching is case-sensitive, like imports on Linux.
    """
    try:
        glob_to_regex(glob)  # a class spanning "/" is refused before any per-segment reading
    except GlobError as error:
        return str(error)
    prefix = next((p for p in _SITE_PREFIXES if glob.startswith(p)), "")
    segments = glob[len(prefix) :].split("/")
    for segment in segments:
        if not _pure_wildcard(segment) and _segment_matches(segment, BYTECODE_CACHE):
            return f"exclude {glob[:200]!r} targets the bytecode cache ({BYTECODE_CACHE})"
    if segments[-1] == "**" and len(segments) > 1:
        if all(_pure_wildcard(segment) for segment in segments[:-1]):
            return f"exclude {glob[:200]!r} excludes the whole tree"
        if _segment_matches(segments[-2], BYTECODE_CACHE):
            # ``core/*/**`` would also drop ``core/__pycache__/`` next to the verified sources.
            return f"exclude {glob[:200]!r} can exclude a bytecode cache ({BYTECODE_CACHE}/)"
        return None  # a directory subtree
    last = segments[-1]
    hidden_ok = bool(prefix)
    for suffix in IMPORTABLE_SUFFIXES:
        if _segment_can_match(last, suffix, hidden_ok=hidden_ok):
            return (
                f"exclude {glob[:200]!r} can match importable files (*{suffix}); exclude a "
                "directory subtree (dir/**) or non-importable files instead"
            )
    return None


def check_excludes(globs) -> None:
    """Raise ``UnsafeExcludeError`` for the first exclude ``unsafe_exclude_reason`` refuses."""
    for glob in globs:
        reason = unsafe_exclude_reason(glob)
        if reason is not None:
            raise UnsafeExcludeError(reason)


class UnsafeExcludeError(GlobError):
    """An exclude glob that would leave importable code unverified (ruling R35)."""
