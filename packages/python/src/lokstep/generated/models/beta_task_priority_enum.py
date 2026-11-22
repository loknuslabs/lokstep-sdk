from typing import Literal

BetaTaskPriorityEnum = Literal["critical", "high", "low", "normal"]

BETA_TASK_PRIORITY_ENUM_VALUES: set[BetaTaskPriorityEnum] = {
    "critical",
    "high",
    "low",
    "normal",
}


def check_beta_task_priority_enum(value: str) -> BetaTaskPriorityEnum:
    if value in BETA_TASK_PRIORITY_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BETA_TASK_PRIORITY_ENUM_VALUES!r}"
    )
