"""Glob translation shared by config validation, the hasher and the verifier."""

from __future__ import annotations

import re

__all__ = ["GlobError", "glob_to_regex", "glob_to_regex_checked"]


class GlobError(ValueError):
    """A glob that is not a valid pattern (for example ``[z-a]``)."""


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
