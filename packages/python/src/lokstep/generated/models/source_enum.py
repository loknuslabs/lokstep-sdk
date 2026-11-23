from typing import Literal

SourceEnum = Literal["beta_program", "group_backfill", "invitation", "manual"]

SOURCE_ENUM_VALUES: set[SourceEnum] = {
    "beta_program",
    "group_backfill",
    "invitation",
    "manual",
}


def check_source_enum(value: str) -> SourceEnum:
    if value in SOURCE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SOURCE_ENUM_VALUES!r}")
