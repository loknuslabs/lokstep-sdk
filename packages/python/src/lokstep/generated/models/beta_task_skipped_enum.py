from typing import Literal

BetaTaskSkippedEnum = Literal[
    "already_assigned",
    "not_in_program",
    "task_closed",
    "task_draft",
    "task_not_found",
    "task_program",
    "task_published",
    "tester_not_active",
    "tester_not_found",
]

BETA_TASK_SKIPPED_ENUM_VALUES: set[BetaTaskSkippedEnum] = {
    "already_assigned",
    "not_in_program",
    "task_closed",
    "task_draft",
    "task_not_found",
    "task_program",
    "task_published",
    "tester_not_active",
    "tester_not_found",
}


def check_beta_task_skipped_enum(value: str) -> BetaTaskSkippedEnum:
    if value in BETA_TASK_SKIPPED_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BETA_TASK_SKIPPED_ENUM_VALUES!r}"
    )
