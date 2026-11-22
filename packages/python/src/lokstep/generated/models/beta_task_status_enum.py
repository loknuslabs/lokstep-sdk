from typing import Literal

BetaTaskStatusEnum = Literal["archived", "closed", "draft", "published"]

BETA_TASK_STATUS_ENUM_VALUES: set[BetaTaskStatusEnum] = {
    "archived",
    "closed",
    "draft",
    "published",
}


def check_beta_task_status_enum(value: str) -> BetaTaskStatusEnum:
    if value in BETA_TASK_STATUS_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BETA_TASK_STATUS_ENUM_VALUES!r}")
