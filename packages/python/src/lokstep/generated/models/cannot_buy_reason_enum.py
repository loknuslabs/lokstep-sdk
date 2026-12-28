from typing import Literal

CannotBuyReasonEnum = Literal[
    "confirming", "has_license", "license_disabled", "not_a_customer", "not_for_sale"
]

CANNOT_BUY_REASON_ENUM_VALUES: set[CannotBuyReasonEnum] = {
    "confirming",
    "has_license",
    "license_disabled",
    "not_a_customer",
    "not_for_sale",
}


def check_cannot_buy_reason_enum(value: str) -> CannotBuyReasonEnum:
    if value in CANNOT_BUY_REASON_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CANNOT_BUY_REASON_ENUM_VALUES!r}"
    )
