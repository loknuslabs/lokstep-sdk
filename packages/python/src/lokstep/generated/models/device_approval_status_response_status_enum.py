from typing import Literal

DeviceApprovalStatusResponseStatusEnum = Literal[
    "approved", "claimed", "denied", "expired", "pending"
]

DEVICE_APPROVAL_STATUS_RESPONSE_STATUS_ENUM_VALUES: set[DeviceApprovalStatusResponseStatusEnum] = {
    "approved",
    "claimed",
    "denied",
    "expired",
    "pending",
}


def check_device_approval_status_response_status_enum(
    value: str,
) -> DeviceApprovalStatusResponseStatusEnum:
    if value in DEVICE_APPROVAL_STATUS_RESPONSE_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_APPROVAL_STATUS_RESPONSE_STATUS_ENUM_VALUES!r}"
    )
