"""Canonical JSON (a subset of RFC 8785 JCS), identical to ``lokstep-services``.

Supported values are str, int, bool, None, list/tuple and dict with str keys. Floats are refused:
signed documents never need them. Integers are plain decimal within +/-(2**53 - 1), where that is
the JCS number form. Object keys sort by UTF-16 code units. Strings are escaped as ECMAScript
``JSON.stringify`` does: ``"`` and ``\\``, the short forms ``\\b \\f \\n \\r \\t``, other control
characters as lowercase ``\\u00xx``, and everything else literal. The output is UTF-8.

Both implementations are checked against ``tests/vectors/canonical.json``, a byte-for-byte copy of
``lokstep-services/tests/enforcement/vectors/canonical.json``.
"""

from __future__ import annotations

import json
import re
from typing import Any

__all__ = ["MAX_SAFE_INTEGER", "canonicalize", "parse_strict_json"]

MAX_SAFE_INTEGER = 2**53 - 1

# json.loads joins valid "\\uD83D\\uDE00" pairs into one code point, so any surrogate left in a
# parsed string is a lone one, which no UTF-8 producer (LokSTEP included) can emit.
_SURROGATE = re.compile("[\ud800-\udfff]")


def _utf16_key(key: str) -> bytes:
    return key.encode("utf-16-be")


def _encode(value: Any, out: list[str]) -> None:
    if value is None:
        out.append("null")
    elif value is True:
        out.append("true")
    elif value is False:
        out.append("false")
    elif isinstance(value, int):
        if abs(value) > MAX_SAFE_INTEGER:
            raise TypeError(
                "Canonical JSON integers must be within +/-(2**53 - 1), the range JCS keeps exact."
            )
        out.append(int.__repr__(value))
    elif isinstance(value, str):
        out.append(json.dumps(value, ensure_ascii=False))
    elif isinstance(value, (list, tuple)):
        out.append("[")
        for index, item in enumerate(value):
            if index:
                out.append(",")
            _encode(item, out)
        out.append("]")
    elif isinstance(value, dict):
        for key in value:
            if not isinstance(key, str):
                raise TypeError(
                    f"Canonical JSON object keys must be str, not {type(key).__name__}."
                )
        out.append("{")
        for index, key in enumerate(sorted(value, key=_utf16_key)):
            if index:
                out.append(",")
            out.append(json.dumps(key, ensure_ascii=False))
            out.append(":")
            _encode(value[key], out)
        out.append("}")
    else:
        raise TypeError(f"Canonical JSON does not support {type(value).__name__} values.")


def canonicalize(obj: Any) -> bytes:
    """Return the canonical UTF-8 bytes of ``obj``. Raises TypeError for unsupported values."""
    out: list[str] = []
    _encode(obj, out)
    return "".join(out).encode("utf-8")


def _no_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON object key {ascii(key)[:120]}")
        result[key] = value
    return result


def _no_float(text: str) -> Any:
    raise ValueError(f"JSON number {text} is not an integer; signed documents carry no floats")


def _no_constant(text: str) -> Any:
    raise ValueError(f"JSON constant {text} is not allowed")


def _reject_lone_surrogates(document: Any) -> None:
    """Walk ``document`` without recursion and refuse a lone surrogate in any key or string."""
    stack = [document]
    while stack:
        value = stack.pop()
        if isinstance(value, str):
            if _SURROGATE.search(value):
                raise ValueError("JSON string contains a lone UTF-16 surrogate")
        elif isinstance(value, dict):
            stack.extend(value.keys())
            stack.extend(value.values())
        elif isinstance(value, list):
            stack.extend(value)


def parse_strict_json(raw: bytes | str) -> Any:
    """
    Parse JSON for signed documents. Raises ValueError for invalid UTF-8, a BOM, duplicate object
    keys, any non-integer number (``1.5``, ``1e3``), ``NaN``/``Infinity``, a lone UTF-16
    surrogate (``"\\ud800"``) in any key or string, and trailing data. Everything it returns can
    be passed to ``canonicalize`` except integers beyond +/-(2**53 - 1).
    """
    if isinstance(raw, bytes):
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValueError(f"not UTF-8: {error}") from None
    elif isinstance(raw, str):
        text = raw
    else:
        raise TypeError("parse_strict_json takes bytes or str")
    if text.startswith("\ufeff"):
        raise ValueError("JSON must not start with a byte order mark")
    try:
        document = json.loads(
            text,
            object_pairs_hook=_no_duplicates,
            parse_float=_no_float,
            parse_constant=_no_constant,
        )
    except json.JSONDecodeError as error:
        raise ValueError(f"invalid JSON: {error}") from None
    except RecursionError:
        raise ValueError("JSON is nested too deeply") from None
    _reject_lone_surrogates(document)
    return document
