from typing import Literal

TaskTypeEnum = Literal[
    "bug_reproduction",
    "compatibility",
    "custom",
    "feature_testing",
    "general",
    "performance",
    "usability",
]

TASK_TYPE_ENUM_VALUES: set[TaskTypeEnum] = {
    "bug_reproduction",
    "compatibility",
    "custom",
    "feature_testing",
    "general",
    "performance",
    "usability",
}


def check_task_type_enum(value: str) -> TaskTypeEnum:
    if value in TASK_TYPE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TASK_TYPE_ENUM_VALUES!r}")
