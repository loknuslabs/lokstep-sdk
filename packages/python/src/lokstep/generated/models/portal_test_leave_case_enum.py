from typing import Literal

PortalTestLeaveCaseEnum = Literal["canceled", "declined", "paid"]

PORTAL_TEST_LEAVE_CASE_ENUM_VALUES: set[PortalTestLeaveCaseEnum] = {
    "canceled",
    "declined",
    "paid",
}


def check_portal_test_leave_case_enum(value: str) -> PortalTestLeaveCaseEnum:
    if value in PORTAL_TEST_LEAVE_CASE_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PORTAL_TEST_LEAVE_CASE_ENUM_VALUES!r}"
    )
