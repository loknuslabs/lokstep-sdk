from typing import Literal

FilterTypeEnum = Literal[
    "ends_with",
    "equals",
    "greater_than",
    "greater_than_or_equal_to",
    "includes",
    "less_than",
    "less_than_or_equal_to",
    "starts_with",
]

FILTER_TYPE_ENUM_VALUES: set[FilterTypeEnum] = {
    "ends_with",
    "equals",
    "greater_than",
    "greater_than_or_equal_to",
    "includes",
    "less_than",
    "less_than_or_equal_to",
    "starts_with",
}


def check_filter_type_enum(value: str) -> FilterTypeEnum:
    if value in FILTER_TYPE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FILTER_TYPE_ENUM_VALUES!r}")
