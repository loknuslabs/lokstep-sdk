from typing import Literal

PaymentCheckoutSessionStatusEnum = Literal["complete", "expired", "open"]

PAYMENT_CHECKOUT_SESSION_STATUS_ENUM_VALUES: set[PaymentCheckoutSessionStatusEnum] = {
    "complete",
    "expired",
    "open",
}


def check_payment_checkout_session_status_enum(value: str) -> PaymentCheckoutSessionStatusEnum:
    if value in PAYMENT_CHECKOUT_SESSION_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PAYMENT_CHECKOUT_SESSION_STATUS_ENUM_VALUES!r}"
    )
