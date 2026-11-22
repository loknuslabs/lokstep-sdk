from typing import Literal

PaymentSubscriptionStatusEnum = Literal[
    "active",
    "canceled",
    "incomplete",
    "incomplete_expired",
    "past_due",
    "paused",
    "trialing",
    "unpaid",
]

PAYMENT_SUBSCRIPTION_STATUS_ENUM_VALUES: set[PaymentSubscriptionStatusEnum] = {
    "active",
    "canceled",
    "incomplete",
    "incomplete_expired",
    "past_due",
    "paused",
    "trialing",
    "unpaid",
}


def check_payment_subscription_status_enum(value: str) -> PaymentSubscriptionStatusEnum:
    if value in PAYMENT_SUBSCRIPTION_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PAYMENT_SUBSCRIPTION_STATUS_ENUM_VALUES!r}"
    )
