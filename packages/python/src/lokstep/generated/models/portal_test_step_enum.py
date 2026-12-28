from typing import Literal

PortalTestStepEnum = Literal["canceled", "declined", "paid", "refunded"]

PORTAL_TEST_STEP_ENUM_VALUES: set[PortalTestStepEnum] = {
    "canceled",
    "declined",
    "paid",
    "refunded",
}


def check_portal_test_step_enum(value: str) -> PortalTestStepEnum:
    if value in PORTAL_TEST_STEP_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORTAL_TEST_STEP_ENUM_VALUES!r}")
