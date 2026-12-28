from typing import Literal

ActivityTypeEnum = Literal[
    "attachment_uploaded",
    "bug_report_submitted",
    "build_downloaded",
    "feedback_submitted",
    "invitation_accepted",
    "joined",
    "legacy",
    "program_accessed",
    "task_completed",
    "task_started",
]

ACTIVITY_TYPE_ENUM_VALUES: set[ActivityTypeEnum] = {
    "attachment_uploaded",
    "bug_report_submitted",
    "build_downloaded",
    "feedback_submitted",
    "invitation_accepted",
    "joined",
    "legacy",
    "program_accessed",
    "task_completed",
    "task_started",
}


def check_activity_type_enum(value: str) -> ActivityTypeEnum:
    if value in ACTIVITY_TYPE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ACTIVITY_TYPE_ENUM_VALUES!r}")
