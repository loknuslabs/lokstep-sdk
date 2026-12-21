import pytest

from lokstep_runtime import ErrorCode, ValidationFailure

SPEC_CODES = """
MANIFEST_NOT_FOUND MANIFEST_SIGNATURE_INVALID UNSUPPORTED_MANIFEST_VERSION KEY_CERTIFICATE_INVALID
BUILD_IDENTITY_INVALID CHECKSUM_MANIFEST_INVALID CHECKSUM_SIGNATURE_INVALID CHECKSUM_MISMATCH
PROTECTED_FILE_MISSING UNEXPECTED_PROTECTED_FILE LICENSE_REQUIRED LICENSE_INVALID LICENSE_EXPIRED
LICENSE_REVOKED BUILD_REVOKED ACTIVATION_LIMIT_REACHED LICENSE_API_UNAVAILABLE
LICENSE_RESPONSE_INVALID LICENSE_GRACE_EXPIRED DEV_MODE_LICENSE_REQUIRED
INSTALLATION_ID_UNAVAILABLE UPDATE_API_UNAVAILABLE
""".split()


def test_every_spec_code_exists_with_its_own_name_as_value():
    for name in SPEC_CODES:
        assert ErrorCode[name].value == name
    # INTERNAL_ERROR is runtime-local (exit 5, Task 16): LokSTEP never sends it.
    assert {code.name for code in ErrorCode} == set(SPEC_CODES) | {"INTERNAL_ERROR"}


def test_codes_compare_as_strings():
    assert ErrorCode.LICENSE_INVALID == "LICENSE_INVALID"
    assert ErrorCode("BUILD_REVOKED") is ErrorCode.BUILD_REVOKED


@pytest.mark.parametrize(
    "code, exit_code",
    [
        (ErrorCode.MANIFEST_NOT_FOUND, 4),
        (ErrorCode.MANIFEST_SIGNATURE_INVALID, 4),
        (ErrorCode.UNSUPPORTED_MANIFEST_VERSION, 4),
        (ErrorCode.KEY_CERTIFICATE_INVALID, 4),
        (ErrorCode.BUILD_IDENTITY_INVALID, 4),
        (ErrorCode.CHECKSUM_MANIFEST_INVALID, 2),
        (ErrorCode.CHECKSUM_SIGNATURE_INVALID, 2),
        (ErrorCode.CHECKSUM_MISMATCH, 2),
        (ErrorCode.PROTECTED_FILE_MISSING, 2),
        (ErrorCode.UNEXPECTED_PROTECTED_FILE, 2),
        (ErrorCode.LICENSE_REQUIRED, 3),
        (ErrorCode.LICENSE_INVALID, 3),
        (ErrorCode.LICENSE_EXPIRED, 3),
        (ErrorCode.LICENSE_REVOKED, 3),
        (ErrorCode.BUILD_REVOKED, 3),
        (ErrorCode.ACTIVATION_LIMIT_REACHED, 3),
        (ErrorCode.LICENSE_API_UNAVAILABLE, 3),
        (ErrorCode.LICENSE_RESPONSE_INVALID, 3),
        (ErrorCode.LICENSE_GRACE_EXPIRED, 3),
        (ErrorCode.DEV_MODE_LICENSE_REQUIRED, 3),
        (ErrorCode.INSTALLATION_ID_UNAVAILABLE, 3),
        (ErrorCode.UPDATE_API_UNAVAILABLE, 0),
        (ErrorCode.INTERNAL_ERROR, 5),
    ],
)
def test_exit_codes(code, exit_code):
    assert code.exit_code == exit_code


def test_only_the_update_check_is_a_warning():
    assert [code for code in ErrorCode if code.is_warning] == [ErrorCode.UPDATE_API_UNAVAILABLE]


def test_validation_failure_carries_code_and_detail():
    failure = ValidationFailure(ErrorCode.CHECKSUM_MISMATCH, "app/main.py changed")
    assert failure.code is ErrorCode.CHECKSUM_MISMATCH
    assert failure.detail == "app/main.py changed"
    assert failure.exit_code == 2
    assert str(failure) == "CHECKSUM_MISMATCH: app/main.py changed"
    assert isinstance(failure, Exception)


def test_validation_failure_str_is_always_encodable():
    failure = ValidationFailure(ErrorCode.KEY_CERTIFICATE_INVALID, "kid app-\ud800 is bad")
    str(failure).encode("utf-8")
    failure.detail.encode("utf-8")
    assert "\\ud800" in failure.detail
