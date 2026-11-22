from typing import Literal

BetaProgramStatusEnum = Literal["active", "archived", "completed", "draft", "paused", "scheduled"]

BETA_PROGRAM_STATUS_ENUM_VALUES: set[BetaProgramStatusEnum] = {
    "active",
    "archived",
    "completed",
    "draft",
    "paused",
    "scheduled",
}


def check_beta_program_status_enum(value: str) -> BetaProgramStatusEnum:
    if value in BETA_PROGRAM_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BETA_PROGRAM_STATUS_ENUM_VALUES!r}"
    )
