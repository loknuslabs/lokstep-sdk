from typing import Literal

BetaTaskAssignmentStatusEnum = Literal[
    "assigned", "completed", "in_progress", "rejected", "skipped"
]

BETA_TASK_ASSIGNMENT_STATUS_ENUM_VALUES: set[BetaTaskAssignmentStatusEnum] = {
    "assigned",
    "completed",
    "in_progress",
    "rejected",
    "skipped",
}


def check_beta_task_assignment_status_enum(value: str) -> BetaTaskAssignmentStatusEnum:
    if value in BETA_TASK_ASSIGNMENT_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BETA_TASK_ASSIGNMENT_STATUS_ENUM_VALUES!r}"
    )
