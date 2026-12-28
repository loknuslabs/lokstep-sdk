from typing import Literal

UserSessionKindEnum = Literal["admin", "api", "browser"]

USER_SESSION_KIND_ENUM_VALUES: set[UserSessionKindEnum] = {
    "admin",
    "api",
    "browser",
}


def check_user_session_kind_enum(value: str) -> UserSessionKindEnum:
    if value in USER_SESSION_KIND_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {USER_SESSION_KIND_ENUM_VALUES!r}"
    )
