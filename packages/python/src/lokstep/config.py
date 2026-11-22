"""Configuration for the LokSTEP Python SDK."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any
from urllib.parse import urlparse


@dataclass(frozen=True)
class LokSTEPConfig:
    """Validated SDK configuration. Timeout and retry delays are milliseconds."""

    base_url: str = "https://api.lokstep.com"
    application_id: str = ""
    api_key: str | None = None
    access_token: str | None = None
    timeout: int = 10_000
    debug: bool = False
    retries: int = 2
    cache: bool = False
    retry_base_delay_ms: int = 200
    http_client: Any = None
    transport: Any = None
    logger: Any = None

    def __post_init__(self) -> None:
        application_id = _required(self.application_id, "application_id")
        base_url = self.base_url.strip().rstrip("/")
        parsed = urlparse(base_url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError("base_url must be an absolute http(s) URL.")
        if not isinstance(self.timeout, int) or isinstance(self.timeout, bool) or self.timeout <= 0:
            raise ValueError("timeout must be a positive number of milliseconds.")
        if not isinstance(self.retries, int) or isinstance(self.retries, bool) or self.retries < 0:
            raise ValueError("retries must be a non-negative integer.")
        if (
            not isinstance(self.retry_base_delay_ms, int)
            or isinstance(self.retry_base_delay_ms, bool)
            or self.retry_base_delay_ms < 0
        ):
            raise ValueError("retry_base_delay_ms must be a non-negative number of milliseconds.")
        object.__setattr__(self, "application_id", application_id)
        object.__setattr__(self, "base_url", base_url)
        object.__setattr__(self, "api_key", _optional(self.api_key, "api_key"))
        object.__setattr__(self, "access_token", _optional(self.access_token, "access_token"))


def _required(value: str, name: str) -> str:
    text = (value or "").strip()
    if not text:
        raise ValueError(f"{name} is required.")
    if "\n" in text or "\r" in text:
        raise ValueError(f"{name} contains an invalid character.")
    return text


def _optional(value: str | None, name: str) -> str | None:
    if value is None:
        return None
    return _required(value, name)
