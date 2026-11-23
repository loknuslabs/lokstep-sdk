from typing import Literal

Role8EaEnum = Literal["admin", "beta_tester", "developer", "user"]

ROLE_8_EA_ENUM_VALUES: set[Role8EaEnum] = {
    "admin",
    "beta_tester",
    "developer",
    "user",
}


def check_role_8_ea_enum(value: str) -> Role8EaEnum:
    if value in ROLE_8_EA_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ROLE_8_EA_ENUM_VALUES!r}")
