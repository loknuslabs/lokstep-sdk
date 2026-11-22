from typing import Literal

AccountTypeEnum = Literal["custom", "express", "standard"]

ACCOUNT_TYPE_ENUM_VALUES: set[AccountTypeEnum] = {
    "custom",
    "express",
    "standard",
}


def check_account_type_enum(value: str) -> AccountTypeEnum:
    if value in ACCOUNT_TYPE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ACCOUNT_TYPE_ENUM_VALUES!r}")
