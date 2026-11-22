from typing import Literal

SyncDirectionEnum = Literal["bidirectional", "inbound", "outbound"]

SYNC_DIRECTION_ENUM_VALUES: set[SyncDirectionEnum] = {
    "bidirectional",
    "inbound",
    "outbound",
}


def check_sync_direction_enum(value: str) -> SyncDirectionEnum:
    if value in SYNC_DIRECTION_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SYNC_DIRECTION_ENUM_VALUES!r}")
