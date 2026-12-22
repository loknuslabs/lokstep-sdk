from typing import Literal

BuildStatusEnum = Literal["abandoned", "finalized", "prepared", "registered", "revoked"]

BUILD_STATUS_ENUM_VALUES: set[BuildStatusEnum] = {
    "abandoned",
    "finalized",
    "prepared",
    "registered",
    "revoked",
}


def check_build_status_enum(value: str) -> BuildStatusEnum:
    if value in BUILD_STATUS_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BUILD_STATUS_ENUM_VALUES!r}")
