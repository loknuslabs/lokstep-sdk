from typing import Literal

BillingTypeEnum = Literal["one_time", "recurring"]

BILLING_TYPE_ENUM_VALUES: set[BillingTypeEnum] = {
    "one_time",
    "recurring",
}


def check_billing_type_enum(value: str) -> BillingTypeEnum:
    if value in BILLING_TYPE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_TYPE_ENUM_VALUES!r}")
