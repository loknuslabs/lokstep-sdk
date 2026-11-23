from typing import Literal

EventTypeEnum = Literal[
    "issue_created",
    "issue_failed",
    "issue_skipped",
    "repository_failed",
    "repository_refreshed",
    "status_synced",
]

EVENT_TYPE_ENUM_VALUES: set[EventTypeEnum] = {
    "issue_created",
    "issue_failed",
    "issue_skipped",
    "repository_failed",
    "repository_refreshed",
    "status_synced",
}


def check_event_type_enum(value: str) -> EventTypeEnum:
    if value in EVENT_TYPE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EVENT_TYPE_ENUM_VALUES!r}")
