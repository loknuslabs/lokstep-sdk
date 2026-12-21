"""Runtime error codes (design §7.4) and the exception that carries them.

Codes are shared with ``lokstep-services``: the license API answers with ``LICENSE_INVALID``,
``LICENSE_REVOKED``, ``BUILD_IDENTITY_INVALID``, ``BUILD_REVOKED``, ``ACTIVATION_LIMIT_REACHED`` and
``DEV_MODE_LICENSE_REQUIRED``; the version check answers ``BUILD_IDENTITY_INVALID``. The rest are
raised locally. Each code maps to the runtime exit code of its stage: 2 integrity, 3 licensing,
4 manifest/config (0 for the one warning-only code).

``INTERNAL_ERROR`` (exit 5) is not in the design's §7.4 list: it is runtime-local, never sent by
LokSTEP, and reports a bug in the runtime itself (an unexpected exception during validation).
"""

from __future__ import annotations

from enum import Enum

__all__ = [
    "EXIT_CONFIG",
    "EXIT_INTEGRITY",
    "EXIT_INTERNAL",
    "EXIT_LICENSING",
    "EXIT_OK",
    "ErrorCode",
    "ValidationFailure",
]

EXIT_OK = 0
EXIT_INTEGRITY = 2
EXIT_LICENSING = 3
EXIT_CONFIG = 4
EXIT_INTERNAL = 5


class ErrorCode(str, Enum):
    # Manifest, signature chain and build identity (exit 4).
    MANIFEST_NOT_FOUND = "MANIFEST_NOT_FOUND"
    MANIFEST_SIGNATURE_INVALID = "MANIFEST_SIGNATURE_INVALID"
    UNSUPPORTED_MANIFEST_VERSION = "UNSUPPORTED_MANIFEST_VERSION"
    KEY_CERTIFICATE_INVALID = "KEY_CERTIFICATE_INVALID"
    BUILD_IDENTITY_INVALID = "BUILD_IDENTITY_INVALID"
    # Integrity (exit 2).
    CHECKSUM_MANIFEST_INVALID = "CHECKSUM_MANIFEST_INVALID"
    CHECKSUM_SIGNATURE_INVALID = "CHECKSUM_SIGNATURE_INVALID"
    CHECKSUM_MISMATCH = "CHECKSUM_MISMATCH"
    PROTECTED_FILE_MISSING = "PROTECTED_FILE_MISSING"
    UNEXPECTED_PROTECTED_FILE = "UNEXPECTED_PROTECTED_FILE"
    # Licensing (exit 3).
    LICENSE_REQUIRED = "LICENSE_REQUIRED"
    LICENSE_INVALID = "LICENSE_INVALID"
    LICENSE_EXPIRED = "LICENSE_EXPIRED"
    LICENSE_REVOKED = "LICENSE_REVOKED"
    BUILD_REVOKED = "BUILD_REVOKED"
    ACTIVATION_LIMIT_REACHED = "ACTIVATION_LIMIT_REACHED"
    LICENSE_API_UNAVAILABLE = "LICENSE_API_UNAVAILABLE"
    LICENSE_RESPONSE_INVALID = "LICENSE_RESPONSE_INVALID"
    LICENSE_GRACE_EXPIRED = "LICENSE_GRACE_EXPIRED"
    DEV_MODE_LICENSE_REQUIRED = "DEV_MODE_LICENSE_REQUIRED"
    INSTALLATION_ID_UNAVAILABLE = "INSTALLATION_ID_UNAVAILABLE"
    # Warning only: a failed update check never blocks startup.
    UPDATE_API_UNAVAILABLE = "UPDATE_API_UNAVAILABLE"
    # Runtime-local (exit 5): an unexpected exception inside the runtime.
    INTERNAL_ERROR = "INTERNAL_ERROR"

    def __str__(self) -> str:
        return self.value

    @property
    def exit_code(self) -> int:
        return _EXIT_CODES[self]

    @property
    def is_warning(self) -> bool:
        return self is ErrorCode.UPDATE_API_UNAVAILABLE


_EXIT_CODES = {
    **dict.fromkeys(
        (
            ErrorCode.MANIFEST_NOT_FOUND,
            ErrorCode.MANIFEST_SIGNATURE_INVALID,
            ErrorCode.UNSUPPORTED_MANIFEST_VERSION,
            ErrorCode.KEY_CERTIFICATE_INVALID,
            ErrorCode.BUILD_IDENTITY_INVALID,
        ),
        EXIT_CONFIG,
    ),
    **dict.fromkeys(
        (
            ErrorCode.CHECKSUM_MANIFEST_INVALID,
            ErrorCode.CHECKSUM_SIGNATURE_INVALID,
            ErrorCode.CHECKSUM_MISMATCH,
            ErrorCode.PROTECTED_FILE_MISSING,
            ErrorCode.UNEXPECTED_PROTECTED_FILE,
        ),
        EXIT_INTEGRITY,
    ),
    **dict.fromkeys(
        (
            ErrorCode.LICENSE_REQUIRED,
            ErrorCode.LICENSE_INVALID,
            ErrorCode.LICENSE_EXPIRED,
            ErrorCode.LICENSE_REVOKED,
            ErrorCode.BUILD_REVOKED,
            ErrorCode.ACTIVATION_LIMIT_REACHED,
            ErrorCode.LICENSE_API_UNAVAILABLE,
            ErrorCode.LICENSE_RESPONSE_INVALID,
            ErrorCode.LICENSE_GRACE_EXPIRED,
            ErrorCode.DEV_MODE_LICENSE_REQUIRED,
            ErrorCode.INSTALLATION_ID_UNAVAILABLE,
        ),
        EXIT_LICENSING,
    ),
    ErrorCode.UPDATE_API_UNAVAILABLE: EXIT_OK,
    ErrorCode.INTERNAL_ERROR: EXIT_INTERNAL,
}
assert set(_EXIT_CODES) == set(ErrorCode)


class ValidationFailure(Exception):
    """A refusal and its code. ``detail`` names files, build IDs, kids or endpoints, no secrets."""

    def __init__(self, code: ErrorCode, detail: str):
        # Lone surrogates become "\\udXXX" text, so str(failure) always encodes as UTF-8.
        detail = str(detail).encode("utf-8", "backslashreplace").decode("utf-8")
        code = ErrorCode(code)
        super().__init__(f"{code.value}: {detail}")
        self.code = code
        self.detail = detail

    @property
    def exit_code(self) -> int:
        return self.code.exit_code
