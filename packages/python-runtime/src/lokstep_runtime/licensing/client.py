"""Online license validation and the startup grace fallback (design D14, D18, §7.2).

``LicenseClient.validate`` asks LokSTEP once and classifies the answer:

==============================================  ==========================================
What came back                                  Result
==============================================  ==========================================
200 with a verified ``valid: true`` payload     ``valid=True``
200 or 4xx with a verified ``valid: false``     ``valid=False``, the signed code (definitive)
connection error, timeout, any other            ``unreachable=True``,
``OSError`` or ``httpx.TransportError``          ``LICENSE_API_UNAVAILABLE``
3xx (redirects are never followed), 408, 429,   ``unreachable=True``,
5xx                                             ``LICENSE_API_UNAVAILABLE``
any other 4xx without a signature: HTML, a      ``unreachable=True``,
gateway's or framework's JSON, a                ``LICENSE_API_UNAVAILABLE`` (ruling R30)
``validation_error``, an empty or oversized
body
LokSTEP's unsigned ``{"payload": {"valid":      ``LICENSE_RESPONSE_INVALID`` (definitive)
false, "error": "LICENSE_INVALID"}}`` (any
4xx); on 200 any unsigned body; a body with a
signature that does not verify, or with a wrong
nonce/build/installation/app; a 200 body over
64 KiB; any other status; any other exception
==============================================  ==========================================

Redirects count as unreachable: LokSTEP never redirects this endpoint, so a 3xx comes from
something between us and it (a captive portal, a misrouted proxy). The same holds for a 4xx that
carries no signed answer (ruling R30): a WAF's 403 page or a gateway's 404 says nothing about the
license. Someone on the network can always make LokSTEP unreachable, so this gives them nothing
more, while refusing at once would let a transient proxy fault stop every replica. The one unsigned
body LokSTEP itself sends (``LICENSE_INVALID`` when the key is unknown and no known build was
sent) stays a definitive refusal.

``validate_with_grace`` runs one validation for a deployment: it takes the installation ID from the
store, saves a valid answer, and when LokSTEP is unreachable falls back to the stored answer within
the build's ``grace_hours`` (rules on ``validate_with_grace``).

The license key goes only into the request body. Logs and error details carry
``mask_license_key`` (the last 4 characters) at most.
"""

from __future__ import annotations

import logging
import re
import secrets
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import UTC, datetime, timedelta
from typing import Any

import httpx

from lokstep_runtime import __version__
from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.installation.store import (
    InstallationStore,
    StoredEnvelope,
    valid_installation_id,
)
from lokstep_runtime.licensing.envelope import (
    SIGNED_FAILURE_CODES,
    LicensePayload,
    mask_license_key,
    same_build_id,
    verify_license_response,
)
from lokstep_runtime.manifest._encoding import safe_repr
from lokstep_runtime.manifest.canonical import parse_strict_json
from lokstep_runtime.manifest.keyring import Keyring, origin_of

__all__ = [
    "CLOCK_SKEW",
    "MAX_RESPONSE_BYTES",
    "REQUEST_TIMEOUT_SECONDS",
    "LicenseClient",
    "LicenseResult",
    "utc_now",
    "validate_with_grace",
]

logger = logging.getLogger("lokstep_runtime")

REQUEST_TIMEOUT_SECONDS = 10.0
MAX_RESPONSE_BYTES = 64 * 1024
CLOCK_SKEW = timedelta(minutes=5)
_UNREACHABLE_STATUSES = frozenset({408, 429})
_SHA256 = re.compile(r"\A[0-9a-f]{64}\Z")


def utc_now() -> datetime:
    return datetime.now(UTC)


@dataclass(frozen=True)
class LicenseResult:
    """
    One validation's outcome.

    ``valid`` is true for a verified success, or (with ``unreachable=True`` and code
    ``LICENSE_API_UNAVAILABLE``) for a grace fallback; ``grace_until`` is then when the fallback
    ends. ``code`` is None for an online success and the refusal's code otherwise. ``issued_at``,
    ``revalidate_after`` and ``license_expires_at`` come from the signed payload when there is one.
    ``envelope`` is the response body (the stored body after a fallback; ``{}`` when there was no
    JSON object). ``detail`` explains a refusal and never holds the license key.
    """

    valid: bool
    code: ErrorCode | None
    issued_at: datetime | None
    revalidate_after: datetime | None
    envelope: dict
    unreachable: bool
    detail: str = ""
    license_expires_at: datetime | None = None
    grace_until: datetime | None = None


def _plain_path(path: Any) -> str:
    if (
        not isinstance(path, str)
        or not path.startswith("/")
        or path.startswith("//")
        or any(ch in path for ch in "?#\\")
        or any(ch.isspace() or ord(ch) < 0x20 or ord(ch) == 0x7F for ch in path)
    ):
        raise ValueError(f"license validation path {safe_repr(path)} must be a plain absolute path")
    return path


class _Unreachable(Exception):
    pass


class _TooLarge(Exception):
    def __init__(self, status: int):
        super().__init__(status)
        self.status = status


def _is_client_error(status: int) -> bool:
    """A 4xx that may carry LokSTEP's answer (408 and 429 are outages)."""
    return 400 <= status < 500 and status not in _UNREACHABLE_STATUSES


def _reads_body(status: int) -> bool:
    return status == 200 or _is_client_error(status)


def _is_lokstep_unsigned_refusal(body: dict) -> bool:
    """LokSTEP's one unsigned answer: ``LICENSE_INVALID`` for an unknown key and no known build."""
    payload = body.get("payload")
    return (
        "signature" not in body
        and isinstance(payload, dict)
        and payload.get("valid") is False
        and payload.get("error") == ErrorCode.LICENSE_INVALID.value
    )


class LicenseClient:
    """
    Validates licenses against ``base_url + path``.

    ``base_url`` must be a normalized origin and ``path`` a plain absolute path; take both from a
    verified manifest (``from_manifest``) or, in dev mode, from ``dev_mode_client``. A bad value is
    a programming mistake and raises ValueError here. ``keyring`` verifies the answers, which must
    be signed for ``app_id``. ``http`` replaces the default client (tests use
    ``httpx.MockTransport``); requests never follow redirects and time out after ``timeout``
    seconds, whichever client is used.
    """

    def __init__(
        self,
        base_url: str,
        path: str,
        keyring: Keyring,
        app_id: str,
        http: httpx.Client | None = None,
        *,
        timeout: float = REQUEST_TIMEOUT_SECONDS,
    ):
        origin = origin_of(base_url)
        if origin != base_url:
            raise ValueError(
                f"base_url {safe_repr(base_url)} must be a normalized origin ({safe_repr(origin)})"
            )
        if not isinstance(keyring, Keyring):
            raise TypeError("keyring must be a Keyring")
        if not isinstance(app_id, str) or not app_id:
            raise ValueError("app_id must be a non-empty string")
        self.origin = origin
        self.path = _plain_path(path)
        self.url = origin + self.path
        self.keyring = keyring
        self.app_id = app_id
        self.timeout = timeout
        self._http = http

    @classmethod
    def from_manifest(
        cls,
        manifest: Any,
        keyring: Keyring,
        http: httpx.Client | None = None,
        *,
        timeout: float = REQUEST_TIMEOUT_SECONDS,
    ) -> LicenseClient:
        """A client for a verified ``RuntimeManifest``: its ``api.license_validation_url``."""
        return cls(
            manifest.api.origin,
            manifest.api.license_validation_path,
            keyring,
            manifest.build.app_id,
            http,
            timeout=timeout,
        )

    # --- one request -------------------------------------------------------------------------

    def validate(
        self,
        *,
        license_key: str,
        installation_id: str,
        build_id: str | None,
        manifest_sha256: str | None,
        dev_mode: bool,
    ) -> LicenseResult:
        """
        Ask LokSTEP once. Refusals and outages are results (classification in the module
        docstring). Raises ``ValidationFailure`` only for arguments that cannot make a request: no
        license key (``LICENSE_REQUIRED``), a bad installation ID (``INSTALLATION_ID_UNAVAILABLE``),
        or ``build_id``/``manifest_sha256`` not matching ``dev_mode`` (``BUILD_IDENTITY_INVALID``).
        """
        if not isinstance(license_key, str) or not license_key:
            raise ValidationFailure(
                ErrorCode.LICENSE_REQUIRED, "no license key (set LOKSTEP_LICENSE_KEY)"
            )
        if not valid_installation_id(installation_id):
            raise ValidationFailure(
                ErrorCode.INSTALLATION_ID_UNAVAILABLE,
                f"installation ID {safe_repr(installation_id)} is not 1-64 characters from "
                "A-Z, a-z, 0-9 and '-'",
            )
        if dev_mode is True:
            if build_id is not None or manifest_sha256 is not None:
                raise ValidationFailure(
                    ErrorCode.BUILD_IDENTITY_INVALID,
                    "dev mode validates without a build: build_id and manifest_sha256 must be None",
                )
        elif dev_mode is False:
            if not isinstance(build_id, str) or not build_id:
                raise ValidationFailure(ErrorCode.BUILD_IDENTITY_INVALID, "no build ID to validate")
            if not isinstance(manifest_sha256, str) or not _SHA256.fullmatch(manifest_sha256):
                raise ValidationFailure(
                    ErrorCode.BUILD_IDENTITY_INVALID,
                    "manifest_sha256 must be the lowercase hex SHA-256 of runtime-manifest.json",
                )
        else:
            raise TypeError("dev_mode must be True or False")

        nonce = secrets.token_urlsafe(32)
        request = {
            "license_key": license_key,
            "installation_id": installation_id,
            "build_id": build_id,
            "runtime_manifest_sha256": manifest_sha256,
            "nonce": nonce,
            "dev_mode": dev_mode,
        }
        masked = mask_license_key(license_key)
        try:
            result = self._exchange(
                request, nonce=nonce, build_id=build_id, installation_id=installation_id
            )
        except Exception as error:  # defense in depth: nothing escapes as a traceback
            result = _refused(
                ErrorCode.LICENSE_RESPONSE_INVALID,
                f"license validation at {self.url} failed unexpectedly ({type(error).__name__})",
            )
        if license_key in result.detail:
            # LokSTEP never echoes the key, but details quote response fields; never pass it on.
            result = replace(result, detail=result.detail.replace(license_key, masked))
        if result.valid:
            logger.info(
                "lokstep-runtime license %s valid for build %s, installation %s (issued %s)",
                masked,
                build_id or "<dev mode>",
                installation_id,
                f"{result.issued_at:%Y-%m-%dT%H:%M:%SZ}",
            )
        elif result.unreachable:
            logger.warning(
                "lokstep-runtime cannot reach LokSTEP to validate license %s: %s",
                masked,
                result.detail,
            )
        else:
            logger.error(
                "lokstep-runtime license %s refused: %s: %s", masked, result.code, result.detail
            )
        return result

    def _post(self, request: dict) -> tuple[int, bytes]:
        http = self._http
        owned = http is None
        if owned:
            http = httpx.Client(
                timeout=self.timeout, follow_redirects=False, verify=True, trust_env=True
            )
        try:
            with http.stream(
                "POST",
                self.url,
                json=request,
                headers={
                    "Accept": "application/json",
                    "User-Agent": f"lokstep-runtime/{__version__}",
                },
                timeout=self.timeout,
                follow_redirects=False,
            ) as response:
                status = response.status_code
                if not _reads_body(status):
                    return status, b""  # classified by status alone; the body is never read
                chunks: list[bytes] = []
                size = 0
                for chunk in response.iter_bytes():
                    size += len(chunk)
                    if size > MAX_RESPONSE_BYTES:
                        raise _TooLarge(status)
                    chunks.append(chunk)
                return status, b"".join(chunks)
        except (httpx.TransportError, OSError) as error:
            raise _Unreachable(f"{type(error).__name__}: {error}") from None
        finally:
            if owned:
                http.close()

    def _exchange(
        self, request: dict, *, nonce: str, build_id: str | None, installation_id: str
    ) -> LicenseResult:
        try:
            status, content = self._post(request)
        except _Unreachable as error:
            return _unreachable(f"{self.url}: {_one_line(str(error))}")
        except _TooLarge as error:
            if _is_client_error(error.status):
                return _unreachable(
                    f"{self.url} answered HTTP {error.status} with a body over "
                    f"{MAX_RESPONSE_BYTES} bytes, which is not a LokSTEP answer"
                )
            return _refused(
                ErrorCode.LICENSE_RESPONSE_INVALID,
                f"license response from {self.url} is too large (over {MAX_RESPONSE_BYTES} bytes)",
            )

        if 300 <= status < 400 or status in _UNREACHABLE_STATUSES or status >= 500:
            what = "redirected (not followed)" if 300 <= status < 400 else "answered"
            return _unreachable(f"{self.url} {what} HTTP {status}")
        client_error = _is_client_error(status)
        if status != 200 and not client_error:
            return _refused(
                ErrorCode.LICENSE_RESPONSE_INVALID,
                f"{self.url} answered HTTP {status}, which is not a license answer",
            )
        try:
            body = parse_strict_json(content)
        except (TypeError, ValueError) as error:
            if client_error:
                return _unreachable(
                    f"{self.url} answered HTTP {status} with a body that is not a LokSTEP answer "
                    "(not JSON)"
                )
            return _refused(
                ErrorCode.LICENSE_RESPONSE_INVALID,
                f"license response (HTTP {status}) is not valid JSON: {_one_line(str(error))}",
            )
        if not isinstance(body, dict):
            if client_error:
                return _unreachable(
                    f"{self.url} answered HTTP {status} with a body that is not a LokSTEP answer "
                    "(not a JSON object)"
                )
            return _refused(
                ErrorCode.LICENSE_RESPONSE_INVALID,
                f"license response (HTTP {status}) is not a JSON object",
            )
        unsigned = _unsigned_detail(body, status)
        if unsigned is not None:
            if client_error and not _is_lokstep_unsigned_refusal(body):
                return _unreachable(
                    f"{self.url} answered HTTP {status} without a signed LokSTEP answer: {unsigned}"
                )
            return _refused(ErrorCode.LICENSE_RESPONSE_INVALID, unsigned, body)
        try:
            payload = verify_license_response(
                body,
                self.keyring,
                app_id=self.app_id,
                origin=self.origin,
                nonce=nonce,
                build_id=build_id,
                installation_id=installation_id,
            )
        except ValidationFailure as failure:
            return _refused(failure.code, f"HTTP {status}: {failure.detail}", body)
        if payload.valid and status != 200:
            return _refused(
                ErrorCode.LICENSE_RESPONSE_INVALID,
                f"license response says valid with HTTP {status}",
                body,
            )
        return _from_payload(payload, body)

    def verify_stored(
        self, raw: Any, *, build_id: str | None, installation_id: str
    ) -> LicensePayload:
        """Re-verify a stored response body in full (no nonce: it was checked on arrival)."""
        return verify_license_response(
            raw,
            self.keyring,
            app_id=self.app_id,
            origin=self.origin,
            nonce=None,
            build_id=build_id,
            installation_id=installation_id,
        )


def _one_line(text: str) -> str:
    return text.replace("\r", " ").replace("\n", " ")[:300]


def _unreachable(detail: str) -> LicenseResult:
    return LicenseResult(
        valid=False,
        code=ErrorCode.LICENSE_API_UNAVAILABLE,
        issued_at=None,
        revalidate_after=None,
        envelope={},
        unreachable=True,
        detail=detail,
    )


def _refused(code: ErrorCode, detail: str, body: dict | None = None) -> LicenseResult:
    return LicenseResult(
        valid=False,
        code=code,
        issued_at=None,
        revalidate_after=None,
        envelope=body or {},
        unreachable=False,
        detail=detail,
    )


def _from_payload(payload: LicensePayload, body: dict) -> LicenseResult:
    if payload.valid:
        return LicenseResult(
            valid=True,
            code=None,
            issued_at=payload.issued_at,
            revalidate_after=payload.revalidate_after,
            envelope=body,
            unreachable=False,
            license_expires_at=payload.license_expires_at,
        )
    return LicenseResult(
        valid=False,
        code=payload.error,
        issued_at=payload.issued_at,
        revalidate_after=None,
        envelope=body,
        unreachable=False,
        detail=(
            f"LokSTEP refused the license ({payload.error.value}) for build "
            f"{safe_repr(payload.build_id)}, installation {safe_repr(payload.installation_id)}"
        ),
    )


def _unsigned_detail(body: dict, status: int) -> str | None:
    """Why an unsigned body is refused, or None when it carries a signature to check."""
    if "signature" in body:
        return None
    if body.get("error") == "validation_error":
        details = body.get("details")
        fields = sorted(str(name) for name in details) if isinstance(details, dict) else []
        named = ", ".join(safe_repr(name, 40) for name in fields[:10]) or "no fields named"
        return (
            f"LokSTEP refused the request as malformed (HTTP {status} validation_error: {named}); "
            "check the runtime version and the installation ID"
        )
    payload = body.get("payload")
    error = payload.get("error") if isinstance(payload, dict) else None
    if error == ErrorCode.LICENSE_INVALID.value:
        return (
            f"unsigned LICENSE_INVALID answer (HTTP {status}): LokSTEP sends this when the key is "
            "unknown, inactive or expired and no known build was sent; an unsigned answer cannot "
            "be trusted either way"
        )
    known = error in {code.value for code in SIGNED_FAILURE_CODES}
    return f"license response (HTTP {status}) is not signed" + (
        f" (claims {error})" if known else ""
    )


# --- startup grace -----------------------------------------------------------------------------


def _grace_expired(detail: str) -> ValidationFailure:
    return ValidationFailure(ErrorCode.LICENSE_GRACE_EXPIRED, detail)


def _now(now: Callable[[], datetime]) -> datetime:
    moment = now()
    if not isinstance(moment, datetime) or moment.utcoffset() is None:
        raise TypeError("now() must return a timezone-aware datetime")
    return moment.astimezone(UTC)


def _installation_id(store: InstallationStore) -> str:
    try:
        installation_id = store.get_or_create_installation_id()
    except ValidationFailure:
        raise
    except Exception as error:
        raise ValidationFailure(
            ErrorCode.INSTALLATION_ID_UNAVAILABLE,
            f"the installation store failed ({type(error).__name__})",
        ) from None
    if not valid_installation_id(installation_id):
        raise ValidationFailure(
            ErrorCode.INSTALLATION_ID_UNAVAILABLE,
            f"the installation store returned an invalid ID {safe_repr(installation_id)}",
        )
    return installation_id


def _fmt(moment: datetime) -> str:
    return f"{moment.astimezone(UTC):%Y-%m-%dT%H:%M:%SZ}"


def validate_with_grace(
    client: LicenseClient,
    store: InstallationStore,
    *,
    license_key: str,
    build_id: str | None,
    manifest_sha256: str | None,
    grace_hours: int,
    now: Callable[[], datetime] = utc_now,
) -> LicenseResult:
    """
    Validate this deployment's license once, falling back to the stored answer while LokSTEP is
    unreachable (D18). ``build_id=None`` (with ``manifest_sha256=None``) is dev mode.

    - Online success: the envelope is saved with ``received_at = now()`` and the result returned.
    - A refusal LokSTEP signed: the stored envelope is dropped and ``ValidationFailure`` raised with
      the signed code. An unsigned or unverifiable answer raises ``LICENSE_RESPONSE_INVALID``
      without touching the store (it proves nothing).
    - Unreachable: the stored envelope is accepted only if its signature re-verifies with the
      client's keyring for this app; its signed payload is ``valid`` and for this build and this
      installation; ``received_at + grace_hours >= now()`` and also
      ``issued_at + grace_hours + 5 min >= now()`` (``received_at`` is local and unsigned, so the
      signed time caps the window); ``now() >= issued_at - 5 min`` and
      ``now() >= received_at - 5 min`` (a clock rolled back); and the license has not expired.
      Otherwise ``LICENSE_GRACE_EXPIRED``. ``grace_hours=0`` never falls back, and dev mode
      (``build_id=None``) always uses 0. A fallback saves nothing and so never extends the window.

    Raises only ``ValidationFailure``, whatever the store or the network does (``TypeError`` for a
    ``now`` that returns a naive datetime, a caller mistake).
    """
    if type(grace_hours) is not int or grace_hours < 0:
        raise ValueError("grace_hours must be an integer >= 0")
    if build_id is None:
        grace_hours = 0  # dev mode never runs offline (design §10: "Dev builds get 0 hours")
    if not isinstance(license_key, str) or not license_key:
        raise ValidationFailure(
            ErrorCode.LICENSE_REQUIRED, "no license key (set LOKSTEP_LICENSE_KEY)"
        )
    dev_mode = build_id is None
    installation_id = _installation_id(store)
    result = client.validate(
        license_key=license_key,
        installation_id=installation_id,
        build_id=build_id,
        manifest_sha256=manifest_sha256,
        dev_mode=dev_mode,
    )

    if result.valid:
        received_at = _now(now)
        try:
            store.save_envelope(
                StoredEnvelope(
                    raw=result.envelope,
                    build_id=build_id,
                    installation_id=installation_id,
                    issued_at=result.issued_at,
                    received_at=received_at,
                )
            )
        except Exception as error:
            logger.warning(
                "lokstep-runtime could not store the license response (%s); the offline "
                "fallback will not be available",
                error if isinstance(error, ValidationFailure) else type(error).__name__,
            )
        return result

    if not result.unreachable:
        if result.code in SIGNED_FAILURE_CODES:
            try:
                store.clear_envelope()
            except Exception as error:
                logger.warning(
                    "lokstep-runtime could not drop the stored license response (%s)",
                    error if isinstance(error, ValidationFailure) else type(error).__name__,
                )
        raise ValidationFailure(result.code, result.detail)

    try:
        return _fall_back(client, store, result, build_id, installation_id, grace_hours, now)
    except OverflowError:
        raise _grace_expired(
            f"LokSTEP is unreachable ({result.detail}) and the stored license response holds a "
            "time outside the supported range"
        ) from None


def _fall_back(
    client: LicenseClient,
    store: InstallationStore,
    result: LicenseResult,
    build_id: str | None,
    installation_id: str,
    grace_hours: int,
    now: Callable[[], datetime],
) -> LicenseResult:
    why = f"LokSTEP is unreachable ({result.detail})"
    if grace_hours == 0:
        raise _grace_expired(f"{why} and this build allows no offline grace (grace_hours=0)")
    try:
        stored = store.load_last_envelope()
    except Exception as error:
        logger.warning(
            "lokstep-runtime cannot load the stored license response (%s)", type(error).__name__
        )
        stored = None
    if not isinstance(stored, StoredEnvelope):
        raise _grace_expired(f"{why} and there is no stored license response to fall back on")
    if not same_build_id(stored.build_id, build_id):
        raise _grace_expired(
            f"{why}; the stored license response is for build {safe_repr(stored.build_id)}, "
            f"not {safe_repr(build_id)}"
        )
    if stored.installation_id != installation_id:
        raise _grace_expired(
            f"{why}; the stored license response is for installation "
            f"{safe_repr(stored.installation_id)}, not {safe_repr(installation_id)}"
        )
    try:
        payload = client.verify_stored(
            stored.raw, build_id=build_id, installation_id=installation_id
        )
    except ValidationFailure as failure:
        raise _grace_expired(f"{why}; the stored license response is not usable: {failure.detail}")
    if not payload.valid:
        raise _grace_expired(f"{why}; the stored license response is not a valid license")

    current = _now(now)
    grace = timedelta(hours=grace_hours)
    issued_at = payload.issued_at
    received_at = stored.received_at.astimezone(UTC)
    if current < issued_at - CLOCK_SKEW or current < received_at - CLOCK_SKEW:
        raise _grace_expired(
            f"{why}; the local clock ({_fmt(current)}) is earlier than the stored response "
            f"(issued {_fmt(issued_at)}, received {_fmt(received_at)}), so it cannot be trusted "
            "for the offline grace period"
        )
    grace_until = min(received_at, issued_at + CLOCK_SKEW) + grace
    if current > grace_until:
        raise _grace_expired(
            f"{why} and the {grace_hours}h grace period after the last successful validation "
            f"({_fmt(received_at)}) ended at {_fmt(grace_until)}"
        )
    if payload.license_expires_at is not None and current > payload.license_expires_at:
        raise _grace_expired(f"{why} and the license expired at {_fmt(payload.license_expires_at)}")

    logger.warning(
        "lokstep-runtime is running on the stored license response (validated %s) because "
        "LokSTEP is unreachable; the offline grace period ends at %s",
        _fmt(received_at),
        _fmt(grace_until),
    )
    return LicenseResult(
        valid=True,
        code=ErrorCode.LICENSE_API_UNAVAILABLE,
        issued_at=issued_at,
        revalidate_after=payload.revalidate_after,
        envelope=stored.raw,
        unreachable=True,
        detail=why,
        license_expires_at=payload.license_expires_at,
        grace_until=grace_until,
    )
