from typing import Literal

AppSigningKeyStatusEnum = Literal["active", "retired", "revoked"]

APP_SIGNING_KEY_STATUS_ENUM_VALUES: set[AppSigningKeyStatusEnum] = {
    "active",
    "retired",
    "revoked",
}


def check_app_signing_key_status_enum(value: str) -> AppSigningKeyStatusEnum:
    if value in APP_SIGNING_KEY_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {APP_SIGNING_KEY_STATUS_ENUM_VALUES!r}"
    )
