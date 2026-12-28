from typing import Literal

RememberDeviceTransportEnum = Literal["body", "cookie"]

REMEMBER_DEVICE_TRANSPORT_ENUM_VALUES: set[RememberDeviceTransportEnum] = {
    "body",
    "cookie",
}


def check_remember_device_transport_enum(value: str) -> RememberDeviceTransportEnum:
    if value in REMEMBER_DEVICE_TRANSPORT_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REMEMBER_DEVICE_TRANSPORT_ENUM_VALUES!r}"
    )
