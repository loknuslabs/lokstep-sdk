"""Strict decoders shared by the keyring, signatures and loaders."""

from __future__ import annotations

import base64
import binascii
import re
from datetime import UTC, datetime
from typing import Any

__all__ = ["decode_b64_strict", "parse_timestamp", "safe_repr"]

_TIMESTAMP = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
_REPR_LIMIT = 120


def safe_repr(value: Any, limit: int = _REPR_LIMIT) -> str:
    """
    An ASCII-only, length-limited repr for untrusted values in error details and logs: control
    characters, lone surrogates and non-ASCII are escaped, so the text always encodes and cannot
    forge log lines.
    """
    text = ascii(value)
    return text if len(text) <= limit else text[: limit - 3] + "..."


def decode_b64_strict(value: Any, *, allow_empty: bool = False) -> bytes:
    """
    Decode standard base64 with padding, accepting only the canonical encoding.

    Refuses non-str input, non-ASCII, whitespace, the URL-safe alphabet, missing or extra padding
    and encodings with non-zero trailing bits (which lenient decoders map onto other values).
    Raises ValueError.
    """
    if not isinstance(value, str):
        raise ValueError("base64 value must be a string")
    if not value and not allow_empty:
        raise ValueError("base64 value is empty")
    try:
        raw = base64.b64decode(value.encode("ascii"), validate=True)
    except (UnicodeEncodeError, binascii.Error, ValueError):
        raise ValueError("value is not standard padded base64") from None
    if base64.b64encode(raw).decode("ascii") != value:
        raise ValueError("value is not canonical standard padded base64")
    return raw


def parse_timestamp(value: Any) -> datetime:
    """Parse ``YYYY-MM-DDTHH:MM:SSZ`` (UTC, second precision) into an aware datetime."""
    if not isinstance(value, str) or _TIMESTAMP.fullmatch(value) is None:
        raise ValueError(f"timestamp {safe_repr(value)} is not YYYY-MM-DDTHH:MM:SSZ")
    try:
        return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    except ValueError:
        raise ValueError(f"timestamp {safe_repr(value)} is not a valid date and time") from None
