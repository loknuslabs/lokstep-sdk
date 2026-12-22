"""Ed25519 signature envelopes and the two-level key chain (design D5, D7).

LokSTEP (``enforcement/services/key_service.py``) wraps every signed document in

    {"schema_version": 1, "kid": "<app kid>", "alg": "Ed25519", "signature": "<b64>",
     "certificate": {...}, "certificate_signature": "<b64>"}

where the certificate is

    {"schema_version": 1, "alg": "Ed25519", "kid", "app_id", "public_key", "not_before",
     "not_after", "root_kid"}

The pinned root signs ``canonicalize(certificate)``; the certified app key signs the payload bytes.
Keys and signatures are standard base64 with padding (``base64.b64encode``) of the raw 32-byte
public key and the raw 64-byte signature; anything else is refused. Certificate validity is judged
at the signed document's ``issued_at`` and never against the local clock.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.manifest._encoding import decode_b64_strict, parse_timestamp, safe_repr
from lokstep_runtime.manifest.canonical import canonicalize
from lokstep_runtime.manifest.keyring import Keyring, RootEntry

__all__ = [
    "ALG",
    "PUBLIC_KEY_LENGTH",
    "SCHEMA_VERSION",
    "SIGNATURE_LENGTH",
    "Certificate",
    "decode_b64_strict",
    "parse_certificate",
    "parse_timestamp",
    "verify_document",
    "verify_envelope",
]

ALG = "Ed25519"
SCHEMA_VERSION = 1
PUBLIC_KEY_LENGTH = 32
SIGNATURE_LENGTH = 64

_ENVELOPE_FIELDS = (
    "schema_version",
    "kid",
    "alg",
    "signature",
    "certificate",
    "certificate_signature",
)
_CERTIFICATE_STR_FIELDS = ("kid", "app_id", "public_key", "not_before", "not_after", "root_kid")


@dataclass(frozen=True)
class Certificate:
    """The required certificate fields, typed. ``raw`` is the certificate as signed (extras too)."""

    kid: str
    app_id: str
    public_key: bytes
    not_before: datetime
    not_after: datetime
    root_kid: str
    raw: dict


def _cert_failure(detail: str) -> ValidationFailure:
    return ValidationFailure(ErrorCode.KEY_CERTIFICATE_INVALID, detail)


def parse_certificate(certificate: Any) -> Certificate:
    """Check the shape and types of a certificate. Raises ``KEY_CERTIFICATE_INVALID``."""
    if not isinstance(certificate, dict):
        raise _cert_failure("certificate is not a JSON object")
    missing = [
        name
        for name in ("schema_version", "alg", *_CERTIFICATE_STR_FIELDS)
        if name not in certificate
    ]
    if missing:
        raise _cert_failure(f"certificate is missing {', '.join(missing)}")
    version = certificate["schema_version"]
    if type(version) is not int or version != SCHEMA_VERSION:
        raise _cert_failure(
            f"certificate schema_version {safe_repr(version)} is not {SCHEMA_VERSION}"
        )
    if certificate["alg"] != ALG:
        raise _cert_failure(f"certificate alg {safe_repr(certificate['alg'])} is not {ALG}")
    for name in _CERTIFICATE_STR_FIELDS:
        value = certificate[name]
        if not isinstance(value, str) or not value:
            raise _cert_failure(f"certificate {name} must be a non-empty string")
    try:
        public_key = decode_b64_strict(certificate["public_key"])
    except ValueError as error:
        raise _cert_failure(f"certificate public_key: {error}") from None
    if len(public_key) != PUBLIC_KEY_LENGTH:
        raise _cert_failure(
            f"certificate public_key is {len(public_key)} bytes, not {PUBLIC_KEY_LENGTH}"
        )
    try:
        not_before = parse_timestamp(certificate["not_before"])
        not_after = parse_timestamp(certificate["not_after"])
    except ValueError as error:
        raise _cert_failure(f"certificate validity: {error}") from None
    return Certificate(
        kid=certificate["kid"],
        app_id=certificate["app_id"],
        public_key=public_key,
        not_before=not_before,
        not_after=not_after,
        root_kid=certificate["root_kid"],
        raw=certificate,
    )


def _signature(value: Any, code: ErrorCode, what: str) -> bytes:
    try:
        raw = decode_b64_strict(value)
    except ValueError as error:
        raise ValidationFailure(code, f"{what}: {error}") from None
    if len(raw) != SIGNATURE_LENGTH:
        raise ValidationFailure(code, f"{what} is {len(raw)} bytes, not {SIGNATURE_LENGTH}")
    return raw


def _verify(public_key: bytes, signature: bytes, data: bytes) -> bool:
    try:
        Ed25519PublicKey.from_public_bytes(public_key).verify(signature, data)
    except (InvalidSignature, ValueError):
        return False
    return True


def verify_envelope(
    payload_bytes: bytes,
    envelope: Any,
    keyring: Keyring,
    *,
    issued_at: datetime,
    expected_app_id: str,
    signature_error: ErrorCode = ErrorCode.MANIFEST_SIGNATURE_INVALID,
) -> RootEntry:
    """
    Verify ``envelope`` over ``payload_bytes`` and return the root that anchors it.

    Checks, in order: the envelope's shape; the certificate's shape and types; ``envelope.kid ==
    certificate.kid``; the certificate's root is in ``keyring`` and signed
    ``canonicalize(certificate)``; ``certificate.app_id == expected_app_id``;
    ``not_before <= issued_at <= not_after``; and the payload signature. Certificate problems
    raise ``KEY_CERTIFICATE_INVALID``; envelope and payload signature problems raise
    ``signature_error`` (``MANIFEST_SIGNATURE_INVALID`` by default). Unknown top-level envelope
    fields (a license response's ``payload``) and extra certificate fields are allowed; the latter
    are covered by the root's signature.

    Whatever ``envelope`` holds, the only exception is ``ValidationFailure``. ``TypeError`` is
    raised only for caller mistakes: non-bytes ``payload_bytes`` or a naive ``issued_at``.
    """
    if not isinstance(payload_bytes, bytes):
        raise TypeError("payload_bytes must be bytes")
    if not isinstance(issued_at, datetime) or issued_at.utcoffset() is None:
        raise TypeError("issued_at must be a timezone-aware datetime")
    if not isinstance(signature_error, ErrorCode):
        raise TypeError("signature_error must be an ErrorCode")
    try:
        return _verify_envelope(
            payload_bytes,
            envelope,
            keyring,
            issued_at=issued_at,
            expected_app_id=expected_app_id,
            signature_error=signature_error,
        )
    except ValidationFailure:
        raise
    except (TypeError, ValueError, KeyError, AttributeError, RecursionError) as error:
        # Defense in depth: nothing an attacker can put in an envelope may escape as a traceback.
        raise ValidationFailure(
            signature_error, f"signature envelope is malformed ({type(error).__name__})"
        ) from None


def verify_document(
    document: Any,
    envelope: Any,
    keyring: Keyring,
    *,
    issued_at: datetime,
    expected_app_id: str,
    signature_error: ErrorCode = ErrorCode.MANIFEST_SIGNATURE_INVALID,
) -> RootEntry:
    """
    Verify ``envelope`` over ``canonicalize(document)``, for documents received as parsed JSON
    (license responses: ``verify_document(body["payload"], body, ...)``).

    A document that cannot be canonicalized (floats, unsafe integers, non-str keys, lone
    surrogates, unsupported types, nesting too deep) raises ``signature_error``. Otherwise this is
    ``verify_envelope``, with the same guarantee that only ``ValidationFailure`` escapes.
    """
    if not isinstance(signature_error, ErrorCode):
        raise TypeError("signature_error must be an ErrorCode")
    try:
        payload_bytes = canonicalize(document)
    except (TypeError, ValueError, RecursionError) as error:
        detail = str(error) if not isinstance(error, RecursionError) else "nested too deeply"
        raise ValidationFailure(
            signature_error, f"signed document is not canonical JSON: {detail}"
        ) from None
    return verify_envelope(
        payload_bytes,
        envelope,
        keyring,
        issued_at=issued_at,
        expected_app_id=expected_app_id,
        signature_error=signature_error,
    )


def _verify_envelope(
    payload_bytes: bytes,
    envelope: Any,
    keyring: Keyring,
    *,
    issued_at: datetime,
    expected_app_id: str,
    signature_error: ErrorCode,
) -> RootEntry:
    if not isinstance(envelope, dict):
        raise ValidationFailure(signature_error, "signature envelope is not a JSON object")
    missing = [name for name in _ENVELOPE_FIELDS if name not in envelope]
    if missing:
        raise ValidationFailure(
            signature_error, f"signature envelope is missing {', '.join(missing)}"
        )
    version = envelope["schema_version"]
    if type(version) is not int or version != SCHEMA_VERSION:
        raise ValidationFailure(
            signature_error,
            f"signature envelope schema_version {safe_repr(version)} is not {SCHEMA_VERSION}",
        )
    if not isinstance(envelope["alg"], str) or envelope["alg"] != ALG:
        raise ValidationFailure(
            signature_error, f"signature alg {safe_repr(envelope['alg'])} is not {ALG}"
        )
    kid = envelope["kid"]
    if not isinstance(kid, str) or not kid:
        raise ValidationFailure(
            signature_error, "signature envelope kid must be a non-empty string"
        )
    signature = _signature(envelope["signature"], signature_error, "signature")

    certificate = parse_certificate(envelope["certificate"])
    cert_kid = safe_repr(certificate.kid)
    if certificate.kid != kid:
        raise _cert_failure(
            f"envelope kid {safe_repr(kid)} does not match certificate kid {cert_kid}"
        )
    root = keyring.roots.get(certificate.root_kid)
    if root is None:
        raise _cert_failure(
            f"certificate {cert_kid} is issued by root {safe_repr(certificate.root_kid)}, "
            "which is not in this runtime's keyring"
        )
    certificate_signature = _signature(
        envelope["certificate_signature"],
        ErrorCode.KEY_CERTIFICATE_INVALID,
        "certificate_signature",
    )
    try:
        certificate_bytes = canonicalize(certificate.raw)
    except (TypeError, ValueError, RecursionError) as error:
        detail = str(error) if not isinstance(error, RecursionError) else "nested too deeply"
        raise _cert_failure(f"certificate {cert_kid} is not canonical JSON: {detail}") from None
    if not _verify(root.public_key, certificate_signature, certificate_bytes):
        raise _cert_failure(f"certificate {cert_kid} is not signed by root {safe_repr(root.kid)}")
    if certificate.app_id != expected_app_id:
        raise _cert_failure(
            f"certificate {cert_kid} is for app {safe_repr(certificate.app_id)}, "
            f"not {safe_repr(expected_app_id)}"
        )
    moment = issued_at.astimezone(UTC)
    if not certificate.not_before <= moment <= certificate.not_after:
        raise _cert_failure(
            f"certificate {cert_kid} is valid {certificate.raw['not_before']} to "
            f"{certificate.raw['not_after']}, not at issued_at {moment:%Y-%m-%dT%H:%M:%SZ}"
        )
    if not _verify(certificate.public_key, signature, payload_bytes):
        raise ValidationFailure(
            signature_error, f"signature by {safe_repr(kid)} does not match the signed bytes"
        )
    return root
