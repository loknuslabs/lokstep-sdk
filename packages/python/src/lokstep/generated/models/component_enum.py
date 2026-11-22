from typing import Literal

ComponentEnum = Literal["client", "other", "server"]

COMPONENT_ENUM_VALUES: set[ComponentEnum] = {
    "client",
    "other",
    "server",
}


def check_component_enum(value: str) -> ComponentEnum:
    if value in COMPONENT_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COMPONENT_ENUM_VALUES!r}")
