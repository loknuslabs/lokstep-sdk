from typing import Literal

Status0D0Enum = Literal["active", "cancelled", "past_due", "trialing"]

STATUS_0D0_ENUM_VALUES: set[Status0D0Enum] = {
    "active",
    "cancelled",
    "past_due",
    "trialing",
}


def check_status_0d0_enum(value: str) -> Status0D0Enum:
    if value in STATUS_0D0_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {STATUS_0D0_ENUM_VALUES!r}")
