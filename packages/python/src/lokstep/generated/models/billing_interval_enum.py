from typing import Literal

BillingIntervalEnum = Literal["day", "month", "week", "year"]

BILLING_INTERVAL_ENUM_VALUES: set[BillingIntervalEnum] = {
    "day",
    "month",
    "week",
    "year",
}


def check_billing_interval_enum(value: str) -> BillingIntervalEnum:
    if value in BILLING_INTERVAL_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_INTERVAL_ENUM_VALUES!r}")
