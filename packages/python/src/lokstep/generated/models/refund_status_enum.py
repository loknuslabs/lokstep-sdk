from typing import Literal

RefundStatusEnum = Literal["cancelled", "failed", "pending", "succeeded"]

REFUND_STATUS_ENUM_VALUES: set[RefundStatusEnum] = {
    "cancelled",
    "failed",
    "pending",
    "succeeded",
}


def check_refund_status_enum(value: str) -> RefundStatusEnum:
    if value in REFUND_STATUS_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REFUND_STATUS_ENUM_VALUES!r}")
