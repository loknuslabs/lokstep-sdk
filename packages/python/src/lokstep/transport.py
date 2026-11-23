"""HTTP transport that adds auth, retries, logging, and caching around httpx2."""

from __future__ import annotations

import time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any
from urllib.parse import urlparse

import httpx2

from lokstep.config import LokSTEPConfig
from lokstep.errors import LokSTEPError, error_from_response
from lokstep.logging import USER_AGENT, create_logger

# Registration is anonymous: a credential would turn it into a staff or forbidden request.
_PUBLIC_MARKERS = ("/api/v1/public/", "/api/v1/license/validate/", "/api/v1/user/register/")


class SdkTransport(httpx2.BaseTransport):
    """Sync transport used by the generated OpenAPI client."""

    def __init__(self, config: LokSTEPConfig, inner: httpx2.BaseTransport | None = None) -> None:
        self._config = config
        self._inner = inner or httpx2.HTTPTransport()
        secrets = [value for value in (config.api_key, config.access_token) if value]
        self._logger = create_logger(config.debug, config.logger, secrets)
        self._cache: dict[str, tuple[float, httpx2.Response]] = {}

    def close(self) -> None:
        self._inner.close()

    def handle_request(self, request: httpx2.Request) -> httpx2.Response:
        method = request.method.upper()
        self._prepare(request)
        idempotent = method in {"GET", "HEAD"}
        attempts = self._config.retries + 1 if idempotent else 1
        cache_key = f"{method} {request.url}"
        if self._config.cache and method == "GET":
            cached = self._cache.get(cache_key)
            if cached and cached[0] > time.time():
                self._log(method, request, 0, cached[1].status_code, 1)
                return self._copy(cached[1], request)
        last_error: Exception | None = None
        for attempt in range(1, attempts + 1):
            started = time.perf_counter()
            timeout = httpx2.Timeout(self._config.timeout / 1000)
            request.extensions["timeout"] = timeout.as_dict()
            try:
                response = self._inner.handle_request(request)
            except httpx2.TimeoutException as error:
                last_error = LokSTEPError(
                    "Request timed out.", code="timeout", retryable=idempotent
                )
                self._log(method, request, _elapsed(started), None, attempt)
                if not idempotent or attempt >= attempts:
                    raise last_error from error
                _sleep(self._delay(attempt, None))
                continue
            except httpx2.TransportError as error:
                last_error = LokSTEPError(
                    "Network request failed.", code="network", retryable=idempotent
                )
                self._log(method, request, _elapsed(started), None, attempt)
                if not idempotent or attempt >= attempts:
                    raise last_error from error
                _sleep(self._delay(attempt, None))
                continue
            self._log(method, request, _elapsed(started), response.status_code, attempt)
            retryable_status = response.status_code == 429 or response.status_code >= 500
            if retryable_status and attempt < attempts:
                response.read()
                _sleep(self._delay(attempt, response))
                continue
            if response.status_code >= 400:
                body = response.read()
                raise error_from_response(response.status_code, response.headers, body)
            if self._config.cache and method == "GET":
                max_age = _max_age(response.headers.get("cache-control"))
                if max_age:
                    response.read()
                    stored = self._copy(response, request)
                    self._cache[cache_key] = (time.time() + max_age, stored)
                    return self._copy(stored, request)
            return response
        if last_error:
            raise last_error
        raise LokSTEPError("Network request failed.", code="network", retryable=True)

    def _prepare(self, request: httpx2.Request) -> None:
        request.headers["user-agent"] = USER_AGENT
        path = urlparse(str(request.url)).path
        if any(marker in path for marker in _PUBLIC_MARKERS):
            request.headers.pop("authorization", None)
            return
        config = self._config
        if not config.api_key and not config.access_token:
            raise LokSTEPError(
                "This endpoint requires an api_key or access_token.",
                code="authentication_required",
                retryable=False,
            )
        if config.api_key:
            request.headers["authorization"] = f"Api-Key {config.api_key}"
        else:
            request.headers["authorization"] = f"Bearer {config.access_token}"

    def _log(
        self,
        method: str,
        request: httpx2.Request,
        duration_ms: int,
        status: int | None,
        attempt: int,
    ) -> None:
        self._logger.debug(
            "lokstep request",
            {
                "method": method,
                "endpoint": urlparse(str(request.url)).path,
                "duration_ms": duration_ms,
                "status": status,
                "attempt": attempt,
            },
        )

    def _delay(self, attempt: int, response: httpx2.Response | None) -> float:
        fallback = min(self._config.retry_base_delay_ms * (2 ** (attempt - 1)), 30_000) / 1000
        if response is None:
            return fallback
        header = response.headers.get("retry-after")
        if not header:
            return fallback
        try:
            return min(max(float(header), 0), 30)
        except ValueError:
            try:
                when = parsedate_to_datetime(header)
            except (TypeError, ValueError):
                return fallback
            if when.tzinfo is None:
                when = when.replace(tzinfo=timezone.utc)
            return min(max((when - datetime.now(timezone.utc)).total_seconds(), 0), 30)

    @staticmethod
    def _copy(response: httpx2.Response, request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(
            status_code=response.status_code,
            headers=response.headers,
            content=response.content,
            request=request,
        )


def _elapsed(started: float) -> int:
    return int((time.perf_counter() - started) * 1000)


def _sleep(seconds: float) -> None:
    if seconds > 0:
        time.sleep(seconds)


def _max_age(header: str | None) -> float | None:
    if not header:
        return None
    for part in header.split(","):
        item = part.strip().lower()
        if item.startswith("max-age="):
            try:
                return float(item.split("=", 1)[1])
            except ValueError:
                return None
    return None


def build_http_client(
    config: LokSTEPConfig, transport: httpx2.BaseTransport | None = None
) -> httpx2.Client:
    if config.http_client is not None:
        return config.http_client
    arguments: dict[str, Any] = {
        "base_url": config.base_url,
        "timeout": httpx2.Timeout(config.timeout / 1000),
        "headers": {"User-Agent": USER_AGENT},
        "transport": transport or SdkTransport(config, config.transport),
        "follow_redirects": False,
    }
    return httpx2.Client(**arguments)
