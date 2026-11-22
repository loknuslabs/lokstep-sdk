from typing import Literal

RequestStatusEnum = Literal["closed", "delivered", "in_progress", "open", "planned", "under_review"]

REQUEST_STATUS_ENUM_VALUES: set[RequestStatusEnum] = {
    "closed",
    "delivered",
    "in_progress",
    "open",
    "planned",
    "under_review",
}


def check_request_status_enum(value: str) -> RequestStatusEnum:
    if value in REQUEST_STATUS_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REQUEST_STATUS_ENUM_VALUES!r}")
