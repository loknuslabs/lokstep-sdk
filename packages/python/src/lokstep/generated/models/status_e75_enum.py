from typing import Literal

StatusE75Enum = Literal["active", "suspended"]

STATUS_E75_ENUM_VALUES: set[StatusE75Enum] = {
    "active",
    "suspended",
}


def check_status_e75_enum(value: str) -> StatusE75Enum:
    if value in STATUS_E75_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {STATUS_E75_ENUM_VALUES!r}")
