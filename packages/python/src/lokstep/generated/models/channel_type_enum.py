from typing import Literal

ChannelTypeEnum = Literal["discord", "slack"]

CHANNEL_TYPE_ENUM_VALUES: set[ChannelTypeEnum] = {
    "discord",
    "slack",
}


def check_channel_type_enum(value: str) -> ChannelTypeEnum:
    if value in CHANNEL_TYPE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHANNEL_TYPE_ENUM_VALUES!r}")
