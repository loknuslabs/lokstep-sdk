from typing import Literal

ErrorEnum = Literal[
    "ACTIVATION_LIMIT_REACHED",
    "BUILD_IDENTITY_INVALID",
    "BUILD_REVOKED",
    "DEV_MODE_LICENSE_REQUIRED",
    "LICENSE_INVALID",
    "LICENSE_REVOKED",
]

ERROR_ENUM_VALUES: set[ErrorEnum] = {
    "ACTIVATION_LIMIT_REACHED",
    "BUILD_IDENTITY_INVALID",
    "BUILD_REVOKED",
    "DEV_MODE_LICENSE_REQUIRED",
    "LICENSE_INVALID",
    "LICENSE_REVOKED",
}


def check_error_enum(value: str) -> ErrorEnum:
    if value in ERROR_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_ENUM_VALUES!r}")
