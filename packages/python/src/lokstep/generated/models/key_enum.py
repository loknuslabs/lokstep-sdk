from typing import Literal

KeyEnum = Literal["automation", "beta", "billing", "builds", "feedback", "licensing"]

KEY_ENUM_VALUES: set[KeyEnum] = {
    "automation",
    "beta",
    "billing",
    "builds",
    "feedback",
    "licensing",
}


def check_key_enum(value: str) -> KeyEnum:
    if value in KEY_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {KEY_ENUM_VALUES!r}")
