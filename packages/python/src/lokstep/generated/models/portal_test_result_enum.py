from typing import Literal

PortalTestResultEnum = Literal["failed", "not_run", "passed", "waiting"]

PORTAL_TEST_RESULT_ENUM_VALUES: set[PortalTestResultEnum] = {
    "failed",
    "not_run",
    "passed",
    "waiting",
}


def check_portal_test_result_enum(value: str) -> PortalTestResultEnum:
    if value in PORTAL_TEST_RESULT_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PORTAL_TEST_RESULT_ENUM_VALUES!r}"
    )
