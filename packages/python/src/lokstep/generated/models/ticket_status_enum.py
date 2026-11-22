from typing import Literal

TicketStatusEnum = Literal["in_progress", "open", "rejected", "resolved"]

TICKET_STATUS_ENUM_VALUES: set[TicketStatusEnum] = {
    "in_progress",
    "open",
    "rejected",
    "resolved",
}


def check_ticket_status_enum(value: str) -> TicketStatusEnum:
    if value in TICKET_STATUS_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_STATUS_ENUM_VALUES!r}")
