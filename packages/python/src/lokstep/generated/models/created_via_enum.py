from typing import Literal

CreatedViaEnum = Literal["automatic", "manual", "rule"]

CREATED_VIA_ENUM_VALUES: set[CreatedViaEnum] = {
    "automatic",
    "manual",
    "rule",
}


def check_created_via_enum(value: str) -> CreatedViaEnum:
    if value in CREATED_VIA_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATED_VIA_ENUM_VALUES!r}")
