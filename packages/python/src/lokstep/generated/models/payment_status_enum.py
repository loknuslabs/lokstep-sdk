from typing import Literal

PaymentStatusEnum = Literal[
    "canceled", "completed", "failed", "partially_refunded", "pending", "processing", "refunded"
]

PAYMENT_STATUS_ENUM_VALUES: set[PaymentStatusEnum] = {
    "canceled",
    "completed",
    "failed",
    "partially_refunded",
    "pending",
    "processing",
    "refunded",
}


def check_payment_status_enum(value: str) -> PaymentStatusEnum:
    if value in PAYMENT_STATUS_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_STATUS_ENUM_VALUES!r}")
