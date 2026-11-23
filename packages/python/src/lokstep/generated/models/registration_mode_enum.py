from typing import Literal

RegistrationModeEnum = Literal["beta", "private", "public"]

REGISTRATION_MODE_ENUM_VALUES: set[RegistrationModeEnum] = {
    "beta",
    "private",
    "public",
}


def check_registration_mode_enum(value: str) -> RegistrationModeEnum:
    if value in REGISTRATION_MODE_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REGISTRATION_MODE_ENUM_VALUES!r}"
    )
