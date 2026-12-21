"""Signed license responses (design §7.2): verification and the checks that stop replays.

LokSTEP (``catalog/services/runtime_license_service.py``) answers every validation it can attribute
to an app with ``{"payload": {...}, schema_version, kid, alg, signature, certificate,
certificate_signature}``, the payload signed by that app's key under the same root chain as the
manifests. A response is accepted only when:

1. the chain verifies (``verify_document``) at the payload's ``issued_at``, for this app;
2. the root that anchors it is bound to the API origin the request went to;
3. the payload's ``app_id``, ``nonce`` (fresh per request), ``build_id`` and ``installation_id``
   are what was sent, so a recorded answer for another request, build or installation is refused;
4. a success carries ``revalidate_after`` (and ``license_expires_at``, null or a time); a failure
   carries one of the codes LokSTEP signs. Failures omit ``revalidate_after`` and
   ``license_expires_at``.

Every problem is ``LICENSE_RESPONSE_INVALID``; nothing else escapes.
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import datetime
from typing import Any

from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.manifest._encoding import parse_timestamp, safe_repr
from lokstep_runtime.manifest.keyring import Keyring
from lokstep_runtime.manifest.signatures import verify_document

__all__ = [
    "SIGNED_FAILURE_CODES",
    "LicensePayload",
    "mask_license_key",
    "verify_license_response",
]

# The refusals LokSTEP signs. Anything else in a signed ``error`` is not an answer we understand.
SIGNED_FAILURE_CODES = frozenset(
    {
        ErrorCode.LICENSE_INVALID,
        ErrorCode.LICENSE_REVOKED,
        ErrorCode.BUILD_IDENTITY_INVALID,
        ErrorCode.BUILD_REVOKED,
        ErrorCode.ACTIVATION_LIMIT_REACHED,
        ErrorCode.DEV_MODE_LICENSE_REQUIRED,
    }
)
_SIGNED_FAILURE_VALUES = {code.value: code for code in SIGNED_FAILURE_CODES}


def mask_license_key(license_key: Any) -> str:
    """``****`` plus the last 4 characters; just ``****`` for keys of 4 characters or fewer."""
    if not isinstance(license_key, str) or len(license_key) <= 4:
        return "****"
    return "****" + "".join(ch if ch.isalnum() or ch == "-" else "?" for ch in license_key[-4:])


@dataclass(frozen=True)
class LicensePayload:
    """A verified license payload. ``error`` is set exactly when ``valid`` is false."""

    valid: bool
    error: ErrorCode | None
    app_id: str
    build_id: str | None
    installation_id: str
    nonce: str
    issued_at: datetime
    revalidate_after: datetime | None
    license_expires_at: datetime | None
    kid: str


def _invalid(detail: str) -> ValidationFailure:
    return ValidationFailure(ErrorCode.LICENSE_RESPONSE_INVALID, detail)


def same_build_id(received: Any, sent: str | None) -> bool:
    """Equal build IDs: both None, or the same UUID however it is spelled."""
    if sent is None or received is None:
        return sent is None and received is None
    if not isinstance(received, str):
        return False
    try:
        return uuid.UUID(received) == uuid.UUID(sent)
    except ValueError:
        return received == sent


def _time(payload: dict, name: str, *, nullable: bool = False) -> datetime | None:
    value = payload.get(name)
    if value is None and nullable:
        return None
    try:
        return parse_timestamp(value)
    except ValueError as error:
        raise _invalid(f"license response {name}: {error}") from None


def verify_license_response(
    body: Any,
    keyring: Keyring,
    *,
    app_id: str,
    origin: str,
    nonce: str | None,
    build_id: str | None,
    installation_id: str,
) -> LicensePayload:
    """
    Verify a signed license response body and return its payload (checks in the module docstring).

    ``nonce=None`` skips the nonce check: that is only for re-verifying a stored response, whose
    nonce was checked when it arrived. Raises only ``ValidationFailure(LICENSE_RESPONSE_INVALID)``.
    """
    try:
        return _verify(
            body,
            keyring,
            app_id=app_id,
            origin=origin,
            nonce=nonce,
            build_id=build_id,
            installation_id=installation_id,
        )
    except ValidationFailure:
        raise
    except (TypeError, ValueError, KeyError, AttributeError, RecursionError) as error:
        raise _invalid(f"license response is malformed ({type(error).__name__})") from None


def _verify(
    body: Any,
    keyring: Keyring,
    *,
    app_id: str,
    origin: str,
    nonce: str | None,
    build_id: str | None,
    installation_id: str,
) -> LicensePayload:
    if not isinstance(body, dict):
        raise _invalid("license response is not a JSON object")
    payload = body.get("payload")
    if not isinstance(payload, dict):
        raise _invalid("license response has no payload object")
    if "signature" not in body:
        raise _invalid("license response is not signed")
    issued_at = _time(payload, "issued_at")
    try:
        root = verify_document(
            payload,
            body,
            keyring,
            issued_at=issued_at,
            expected_app_id=app_id,
            signature_error=ErrorCode.LICENSE_RESPONSE_INVALID,
        )
    except ValidationFailure as failure:
        if failure.code is ErrorCode.LICENSE_RESPONSE_INVALID:
            raise
        # A certificate problem in a license answer is a bad answer, not a bad build (exit 3).
        raise _invalid(f"license response {failure.code.value}: {failure.detail}") from None
    if origin not in root.api_origins:
        raise _invalid(
            f"license response is signed under root {safe_repr(root.kid)}, which is not bound to "
            f"{safe_repr(origin)} ({root.environment}: {', '.join(root.api_origins)})"
        )

    valid = payload.get("valid")
    if type(valid) is not bool:
        raise _invalid("license response valid must be true or false")
    if payload.get("app_id") != app_id:
        raise _invalid(
            f"license response is for app {safe_repr(payload.get('app_id'))}, "
            f"not {safe_repr(app_id)}"
        )
    if nonce is not None and payload.get("nonce") != nonce:
        raise _invalid("license response nonce is not the one sent (a replayed or stale answer)")
    if not isinstance(payload.get("nonce"), str):
        raise _invalid("license response nonce must be a string")
    if not same_build_id(payload.get("build_id"), build_id):
        raise _invalid(
            f"license response is for build {safe_repr(payload.get('build_id'))}, "
            f"not {safe_repr(build_id)}"
        )
    if payload.get("installation_id") != installation_id:
        raise _invalid(
            f"license response is for installation {safe_repr(payload.get('installation_id'))}, "
            f"not {safe_repr(installation_id)}"
        )

    if valid:
        if "error" in payload:
            raise _invalid("license response is valid but carries an error")
        revalidate_after = _time(payload, "revalidate_after")
        if "license_expires_at" not in payload:
            raise _invalid("license response has no license_expires_at")
        license_expires_at = _time(payload, "license_expires_at", nullable=True)
        error = None
    else:
        raw_error = payload.get("error")
        error = _SIGNED_FAILURE_VALUES.get(raw_error) if isinstance(raw_error, str) else None
        if error is None:
            raise _invalid(f"license response carries an unknown error {safe_repr(raw_error)}")
        revalidate_after = None
        license_expires_at = None

    return LicensePayload(
        valid=valid,
        error=error,
        app_id=app_id,
        build_id=payload.get("build_id"),
        installation_id=installation_id,
        nonce=payload["nonce"],
        issued_at=issued_at,
        revalidate_after=revalidate_after,
        license_expires_at=license_expires_at,
        kid=body["kid"],
    )
