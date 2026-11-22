from typing import Literal

BetaTesterStatusEnum = Literal["active", "inactive", "invited", "removed", "suspended"]

BETA_TESTER_STATUS_ENUM_VALUES: set[BetaTesterStatusEnum] = {
    "active",
    "inactive",
    "invited",
    "removed",
    "suspended",
}


def check_beta_tester_status_enum(value: str) -> BetaTesterStatusEnum:
    if value in BETA_TESTER_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BETA_TESTER_STATUS_ENUM_VALUES!r}"
    )
