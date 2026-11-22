from typing import Literal

V1PublicAppsListCategory = Literal[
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

V1_PUBLIC_APPS_LIST_CATEGORY_VALUES: set[V1PublicAppsListCategory] = {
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


def check_v1_public_apps_list_category(value: str) -> V1PublicAppsListCategory:
    if value in V1_PUBLIC_APPS_LIST_CATEGORY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {V1_PUBLIC_APPS_LIST_CATEGORY_VALUES!r}"
    )
