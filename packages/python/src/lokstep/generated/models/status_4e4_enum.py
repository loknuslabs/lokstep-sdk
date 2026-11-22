from typing import Literal

Status4E4Enum = Literal["blocked", "closed", "in_progress", "open", "resolved", "triaged"]

STATUS_4E4_ENUM_VALUES: set[Status4E4Enum] = {
    "blocked",
    "closed",
    "in_progress",
    "open",
    "resolved",
    "triaged",
}


def check_status_4e4_enum(value: str) -> Status4E4Enum:
    if value in STATUS_4E4_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {STATUS_4E4_ENUM_VALUES!r}")
