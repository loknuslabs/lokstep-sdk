"""The anonymous update check (design §7.2, D10): ``POST version_check_url`` with ``{build_id}``.

LokSTEP (``catalog/control/runtime_version_controller.py``) answers::

    200 {"update_available": true, "latest": {"build_id", "version", "release_link", "released_at"}}
    200 {"update_available": false, "latest": null}
    400 {"error": "validation_error", ...}   404 {"error": "BUILD_IDENTITY_INVALID"}

The request carries the build ID only: no license key, installation ID or credentials. The answer
is unsigned and only ever logged, so it cannot change what the runtime does. ``check_for_update``
never raises and ``start_update_check`` runs it on a daemon thread, so neither a failure nor a slow
answer can block or fail startup: a failure is logged as the warning ``UPDATE_API_UNAVAILABLE``.
"""

from __future__ import annotations

import logging
import threading
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

import httpx

from lokstep_runtime import __version__
from lokstep_runtime.errors import ErrorCode
from lokstep_runtime.manifest._encoding import safe_repr
from lokstep_runtime.manifest.canonical import parse_strict_json
from lokstep_runtime.manifest.keyring import origin_of

__all__ = [
    "MAX_UPDATE_RESPONSE_BYTES",
    "UPDATE_CHECK_TIMEOUT_SECONDS",
    "UpdateInfo",
    "check_for_update",
    "log_update_info",
    "start_update_check",
]

logger = logging.getLogger("lokstep_runtime")

UPDATE_CHECK_TIMEOUT_SECONDS = 5.0
MAX_UPDATE_RESPONSE_BYTES = 16 * 1024


@dataclass(frozen=True)
class UpdateInfo:
    """What LokSTEP said. Every field but ``update_available`` is None when there is no update."""

    update_available: bool
    build_id: str | None = None
    version: str | None = None
    release_link: str | None = None
    released_at: datetime | None = None


class _Unusable(Exception):
    pass


def _optional_str(latest: dict, name: str) -> str | None:
    value = latest.get(name)
    if value is None:
        return None
    if not isinstance(value, str):
        raise _Unusable(f"latest.{name} is not a string")
    return value


def _released_at(value: Any) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if moment.utcoffset() is None:
        return None
    return moment.astimezone(UTC)


def _parse(content: bytes) -> UpdateInfo:
    try:
        body = parse_strict_json(content)
    except (TypeError, ValueError):
        raise _Unusable("the answer is not JSON") from None
    if not isinstance(body, dict):
        raise _Unusable("the answer is not a JSON object")
    available = body.get("update_available")
    if type(available) is not bool:
        raise _Unusable("update_available is not true or false")
    if not available:
        return UpdateInfo(update_available=False)
    latest = body.get("latest")
    if not isinstance(latest, dict):
        raise _Unusable("update_available is true but latest is not an object")
    build_id = _optional_str(latest, "build_id")
    version = _optional_str(latest, "version")
    if not build_id or not version:
        raise _Unusable("latest has no build_id or version")
    return UpdateInfo(
        update_available=True,
        build_id=build_id,
        version=version,
        release_link=_optional_str(latest, "release_link"),
        released_at=_released_at(latest.get("released_at")),
    )


def _post(url: str, build_id: str, http: httpx.Client | None, timeout: float) -> UpdateInfo:
    owned = http is None
    client = http or httpx.Client(timeout=timeout, follow_redirects=False, trust_env=True)
    try:
        with client.stream(
            "POST",
            url,
            json={"build_id": build_id},
            headers={"Accept": "application/json", "User-Agent": f"lokstep-runtime/{__version__}"},
            timeout=timeout,
            follow_redirects=False,
        ) as response:
            if response.status_code != 200:
                raise _Unusable(f"HTTP {response.status_code}")
            chunks: list[bytes] = []
            size = 0
            for chunk in response.iter_bytes():
                size += len(chunk)
                if size > MAX_UPDATE_RESPONSE_BYTES:
                    raise _Unusable(f"the answer is over {MAX_UPDATE_RESPONSE_BYTES} bytes")
                chunks.append(chunk)
    finally:
        if owned:
            client.close()
    return _parse(b"".join(chunks))


def check_for_update(
    base_url: str,
    path: str,
    build_id: str,
    http: httpx.Client | None = None,
    *,
    timeout: float = UPDATE_CHECK_TIMEOUT_SECONDS,
) -> UpdateInfo | None:
    """
    Ask LokSTEP whether a newer build exists for ``build_id``. ``base_url`` is the verified
    manifest's API origin, ``path`` its ``version_check_path``.

    Returns the answer, or None when there is no usable answer (logged as the warning
    ``UPDATE_API_UNAVAILABLE``). Never raises and never follows redirects.
    """
    url = "<unknown>"
    try:
        if not isinstance(build_id, str) or not build_id:
            raise _Unusable("there is no build ID to check")
        if not isinstance(path, str) or not path.startswith("/") or path.startswith("//"):
            raise _Unusable(f"the version check path {safe_repr(path)} is not an absolute path")
        url = origin_of(base_url) + path
        return _post(url, build_id, http, timeout)
    except Exception as error:
        reason = str(error) if isinstance(error, _Unusable) else type(error).__name__
        logger.warning(
            "lokstep-runtime %s: the update check at %s failed (%s); startup is not affected",
            ErrorCode.UPDATE_API_UNAVAILABLE.value,
            safe_repr(url),
            reason.replace("\r", " ").replace("\n", " ")[:300],
        )
        return None


def log_update_info(info: UpdateInfo | None, build_id: str) -> None:
    """Log what ``check_for_update`` found (a failure was already logged there)."""
    if info is None:
        return
    if not info.update_available:
        logger.info("lokstep-runtime build %s is up to date", safe_repr(build_id))
        return
    released = f"{info.released_at:%Y-%m-%dT%H:%M:%SZ}" if info.released_at else "unknown"
    logger.warning(
        "lokstep-runtime: a newer build is available: version %s (build %s, released %s)%s",
        safe_repr(info.version),
        safe_repr(info.build_id),
        released,
        f": {safe_repr(info.release_link)}" if info.release_link else "",
    )


def start_update_check(
    base_url: str,
    path: str,
    build_id: str,
    http: httpx.Client | None = None,
    *,
    timeout: float = UPDATE_CHECK_TIMEOUT_SECONDS,
) -> threading.Thread:
    """Run ``check_for_update`` on a daemon thread that logs the result. Returns the thread."""

    def run() -> None:
        try:
            log_update_info(
                check_for_update(base_url, path, build_id, http, timeout=timeout), build_id
            )
        except Exception as error:  # pragma: no cover - check_for_update never raises
            logger.warning("lokstep-runtime update check failed (%s)", type(error).__name__)

    thread = threading.Thread(target=run, name="lokstep-update-check", daemon=True)
    thread.start()
    return thread
