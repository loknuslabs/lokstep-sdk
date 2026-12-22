"""Redacting logger for the LokSTEP Python SDK."""

from __future__ import annotations

import logging
from typing import Any, Protocol

SDK_VERSION = "0.5.0"
USER_AGENT = f"lokstep-sdk-python/{SDK_VERSION}"

_SENSITIVE = {
    "authorization",
    "api_key",
    "apikey",
    "access_token",
    "accesstoken",
    "token",
    "invitation",
    "invitation_token",
    "password",
    "secret",
    "cookie",
    "set-cookie",
}


class SdkLogger(Protocol):
    def debug(self, message: str, fields: dict[str, Any] | None = None) -> None:
        """Record a redacted diagnostic event."""


def redact(value: Any, secrets: list[str] | None = None) -> Any:
    hidden = [secret for secret in (secrets or []) if secret]
    if isinstance(value, list):
        return [redact(item, hidden) for item in value]
    if isinstance(value, dict):
        output: dict[str, Any] = {}
        for key, item in value.items():
            output[str(key)] = "[redacted]" if str(key) in _SENSITIVE else redact(item, hidden)
        return output
    if isinstance(value, str):
        text = value
        for secret in hidden:
            text = text.replace(secret, "[redacted]")
        lowered = text.strip().lower()
        if lowered.startswith("api-key ") or lowered.startswith("bearer "):
            return "[redacted]"
        return text
    return value


class _DefaultLogger:
    def __init__(self, enabled: bool) -> None:
        self._enabled = enabled
        self._logger = logging.getLogger("lokstep")

    def debug(self, message: str, fields: dict[str, Any] | None = None) -> None:
        if self._enabled:
            self._logger.debug("%s %s", message, fields or {})


def create_logger(debug: bool, logger: SdkLogger | None, secrets: list[str]) -> SdkLogger:
    target = logger or _DefaultLogger(debug)

    def debug(message: str, fields: dict[str, Any] | None = None) -> None:
        safe = redact(fields, secrets)
        target.debug(message, safe if isinstance(safe, dict) else None)

    class _Bound:
        def debug(self, message: str, fields: dict[str, Any] | None = None) -> None:
            debug(message, fields)

    return _Bound()
