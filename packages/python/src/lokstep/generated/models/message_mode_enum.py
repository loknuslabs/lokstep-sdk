from typing import Literal

MessageModeEnum = Literal["inherit", "raw", "template"]

MESSAGE_MODE_ENUM_VALUES: set[MessageModeEnum] = {
    "inherit",
    "raw",
    "template",
}


def check_message_mode_enum(value: str) -> MessageModeEnum:
    if value in MESSAGE_MODE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MESSAGE_MODE_ENUM_VALUES!r}")
