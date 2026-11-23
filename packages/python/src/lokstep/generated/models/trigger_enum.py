from typing import Literal

TriggerEnum = Literal["created", "status_changed"]

TRIGGER_ENUM_VALUES: set[TriggerEnum] = {
    "created",
    "status_changed",
}


def check_trigger_enum(value: str) -> TriggerEnum:
    if value in TRIGGER_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRIGGER_ENUM_VALUES!r}")
