from typing import Literal

StatusF65Enum = Literal[
    "accepted", "closed", "in_progress", "rejected", "resolved", "reviewing", "submitted"
]

STATUS_F65_ENUM_VALUES: set[StatusF65Enum] = {
    "accepted",
    "closed",
    "in_progress",
    "rejected",
    "resolved",
    "reviewing",
    "submitted",
}


def check_status_f65_enum(value: str) -> StatusF65Enum:
    if value in STATUS_F65_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {STATUS_F65_ENUM_VALUES!r}")
