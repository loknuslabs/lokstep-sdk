from typing import Literal

PortalCheckoutStatusEnum = Literal["expired", "open", "paid", "refunded"]

PORTAL_CHECKOUT_STATUS_ENUM_VALUES: set[PortalCheckoutStatusEnum] = {
    "expired",
    "open",
    "paid",
    "refunded",
}


def check_portal_checkout_status_enum(value: str) -> PortalCheckoutStatusEnum:
    if value in PORTAL_CHECKOUT_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PORTAL_CHECKOUT_STATUS_ENUM_VALUES!r}"
    )
