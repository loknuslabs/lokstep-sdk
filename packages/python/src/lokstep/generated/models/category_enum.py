from typing import Literal

CategoryEnum = Literal[
    "business",
    "commerce",
    "communication",
    "developer_tools",
    "education",
    "entertainment",
    "finance",
    "health",
    "other",
    "productivity",
    "security",
]

CATEGORY_ENUM_VALUES: set[CategoryEnum] = {
    "business",
    "commerce",
    "communication",
    "developer_tools",
    "education",
    "entertainment",
    "finance",
    "health",
    "other",
    "productivity",
    "security",
}


def check_category_enum(value: str) -> CategoryEnum:
    if value in CATEGORY_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CATEGORY_ENUM_VALUES!r}")
