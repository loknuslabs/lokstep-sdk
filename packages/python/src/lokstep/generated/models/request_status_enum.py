from typing import Literal

RequestStatusEnum = Literal[
    "canceled", "closed", "delivered", "in_progress", "open", "planned", "rejected", "under_review"
]

REQUEST_STATUS_ENUM_VALUES: set[RequestStatusEnum] = {
    "canceled",
    "closed",
    "delivered",
    "in_progress",
    "open",
    "planned",
    "rejected",
    "under_review",
}


def check_request_status_enum(value: str) -> RequestStatusEnum:
    if value in REQUEST_STATUS_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REQUEST_STATUS_ENUM_VALUES!r}")
