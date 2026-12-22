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


def parse_class(text: str, start: int) -> tuple[int, str] | None:
    """
    The character class opening at ``text[start] == "["``, read the way ``fnmatch`` reads it
    (ruling R38): ``!`` right after ``[`` negates (``^`` is a literal), a ``]`` right after
    ``[`` or ``[!`` is a literal, ``-`` is a literal first or last, ``a-z`` is a range, and a
    backslash is a literal.
    Returns ``(index after the closing ], regex)``, or None when there is no closing ``]`` (then
    ``[`` is a literal). The regex never matches ``/``. Raises ``GlobError`` for a class holding
    ``/`` (it would span two path segments) or a reversed range such as ``z-a`` (fnmatch would
    silently drop it; a manifest glob must mean what it says).
    """
    j = start + 1
    negate = j < len(text) and text[j] == "!"
    if negate:
        j += 1
    body_start = j
    if j < len(text) and text[j] == "]":
        j += 1
    close = text.find("]", j)
    if close == -1:
        return None
    body = text[body_start:close]
    if "/" in body:
        raise GlobError(f"invalid glob {text[:80]!r}: a character class may not contain '/'")
    items: list[str] = []
    k = 0
    while k < len(body):
        if k + 2 < len(body) and body[k + 1] == "-":
            low, high = body[k], body[k + 2]
            if low > high:
                raise GlobError(
                    f"invalid glob {text[:80]!r}: reversed range {low}-{high} in a character class"
                )
            items.append(f"{re.escape(low)}-{re.escape(high)}")
            k += 3
        else:
            items.append(re.escape(body[k]))
            k += 1
    members = "".join(items)
    # A class never matches "/", so it cannot cross a directory boundary.
    regex = f"[^/{members}]" if negate else f"(?!/)[{members}]"
    return close + 1, regex


def glob_to_regex(glob: str) -> str:
    """
    Translate a manifest glob to a regex (use with ``re.fullmatch`` and ``re.DOTALL``).

    ``*`` and ``?`` never cross ``/``. ``**`` as a whole path segment matches any depth: ``**/``
    matches zero or more directories, a trailing ``/**`` matches everything below. ``**`` inside
    a segment acts as ``*``. ``[abc]``/``[!abc]`` are character classes with ``fnmatch``
    semantics (``parse_class``); a ``[`` with no closing ``]`` is a literal. A class may not
    contain ``/`` (``GlobError``): it would otherwise span two path segments as one class, so
    ``*[./]py`` would mean ``*.py`` to the regex while a per-segment reading saw two segments.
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
            parsed = parse_class(glob, i)
            if parsed is None:
                out.append(re.escape(char))
                i += 1
                continue
            i, regex = parsed
            out.append(regex)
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
        elif char == "[" and (parsed := parse_class(segment, i)) is not None:
            i, regex = parsed  # the very parser glob_to_regex uses
            tokens.append(("set", re.compile(regex, re.DOTALL)))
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
      (``site`` processes hidden ``.pth`` files before Python 3.13), and so does the bare name
      ``.pth`` (an empty stem; a bare ``.py``/``.so`` names no module and is not refused);
    * a whole-tree exclude (``**``, ``*/**``, ``@site-packages/**``), or a subtree exclude whose
      directory can be a bytecode cache (``core/*/**``, ``core/**/**``).

    A directory-subtree exclude ending ``/**`` whose directory part names at least one
    directory (``media/**``, ``**/node_modules/**``) is allowed: code under it is unprotected,
    and ruling R28 refuses to import from such a directory.

    "Can match" is decided exactly for the glob language (see ``_segment_can_match``), over all
    names, non-ASCII included (ruling R37). Matching is case-sensitive, like imports on Linux.
    """
    try:
        # A class spanning "/", a reversed range or any regex that does not compile is refused
        # before any per-segment reading.
        glob_to_regex_checked(glob)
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
    # In a site directory, ``site`` runs a file named exactly ".pth" too (Python <= 3.12). No
    # other suffix has an importable empty stem: ".py", ".pyc", ".pyd", ".so" name no module.
    if hidden_ok and _segment_matches(last, ".pth"):
        return f"exclude {glob[:200]!r} can match the startup hook '.pth'"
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
