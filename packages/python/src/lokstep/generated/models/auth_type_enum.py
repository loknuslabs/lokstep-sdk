from typing import Literal

AuthTypeEnum = Literal["app_installation", "token"]

AUTH_TYPE_ENUM_VALUES: set[AuthTypeEnum] = {
    "app_installation",
    "token",
}


def check_auth_type_enum(value: str) -> AuthTypeEnum:
    if value in AUTH_TYPE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {AUTH_TYPE_ENUM_VALUES!r}")
