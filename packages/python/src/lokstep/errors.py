"""LokSTEP SDK errors."""

from __future__ import annotations

import json
import re
from typing import Any

_TRACE = re.compile(
    r"traceback \(most recent call last\)|^\s*at\s+.+\(.+:\d+:\d+\)", re.IGNORECASE | re.MULTILINE
)
_REQUEST_ID_HEADERS = ("x-request-id", "request-id")


class LokSTEPError(Exception):
    """Normalized error returned by the LokSTEP SDK."""

    def __init__(
        self,
        message: str,
        *,
        status: int | None = None,
        code: str | None = None,
        request_id: str | None = None,
        retryable: bool = False,
        details: Any = None,
    ) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.request_id = request_id
        self.retryable = retryable
        self.details = details


REGISTRATION_CLOSED_CODE = "registration_closed"


class RegistrationClosedError(LokSTEPError):
    """The application is private and is not accepting registrations (or trials) yet.

    Show the user a "not ready" message instead of a generic failure.
    """

    def __init__(
        self,
        message: str,
        *,
        status: int | None = 403,
        request_id: str | None = None,
        registration_mode: str = "private",
        details: Any = None,
    ) -> None:
        super().__init__(
            message,
            status=status,
            code=REGISTRATION_CLOSED_CODE,
            request_id=request_id,
            retryable=False,
            details=details,
        )
        self.registration_mode = registration_mode


def unsupported(name: str) -> LokSTEPError:
    return LokSTEPError(
        f"lokstep.public.{name} is not in the OpenAPI contract.",
        code="unsupported",
        retryable=False,
    )


def _request_id(headers: Any) -> str | None:
    for name in _REQUEST_ID_HEADERS:
        value = headers.get(name)
        if value:
            return str(value)
    return None


def error_from_response(status: int, headers: Any, body: bytes) -> LokSTEPError:
    retryable = status == 429 or status >= 500
    fallback = f"Request failed with status {status}"
    request_id = _request_id(headers)
    text = body.decode("utf-8", errors="replace").strip()
    if not text:
        return LokSTEPError(fallback, status=status, request_id=request_id, retryable=retryable)
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        return LokSTEPError(fallback, status=status, request_id=request_id, retryable=retryable)
    if not isinstance(parsed, dict):
        return LokSTEPError(fallback, status=status, request_id=request_id, retryable=retryable)
    for key in ("traceback", "trace", "stack", "exception"):
        parsed.pop(key, None)
    code = parsed.get("code") if isinstance(parsed.get("code"), str) else None
    detail = parsed.get("detail")
    if status == 403 and code == REGISTRATION_CLOSED_CODE:
        mode = parsed.get("registration_mode")
        return RegistrationClosedError(
            detail if isinstance(detail, str) and not _TRACE.search(detail) else fallback,
            status=status,
            request_id=request_id,
            registration_mode=mode if isinstance(mode, str) else "private",
        )
    if isinstance(detail, str) and not _TRACE.search(detail):
        return LokSTEPError(
            detail, status=status, code=code, request_id=request_id, retryable=retryable
        )
    if isinstance(detail, (list, dict)):
        return LokSTEPError(
            fallback,
            status=status,
            code=code,
            request_id=request_id,
            retryable=retryable,
            details=detail,
        )
    for key in ("message", "error"):
        value = parsed.get(key)
        if isinstance(value, str) and not _TRACE.search(value):
            return LokSTEPError(
                value, status=status, code=code, request_id=request_id, retryable=retryable
            )
    return LokSTEPError(
        fallback, status=status, code=code, request_id=request_id, retryable=retryable
    )
