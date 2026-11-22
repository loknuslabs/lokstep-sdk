from typing import Literal

Priority1AfEnum = Literal["high", "low", "normal", "urgent"]

PRIORITY_1_AF_ENUM_VALUES: set[Priority1AfEnum] = {
    "high",
    "low",
    "normal",
    "urgent",
}


def check_priority_1_af_enum(value: str) -> Priority1AfEnum:
    if value in PRIORITY_1_AF_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRIORITY_1_AF_ENUM_VALUES!r}")
