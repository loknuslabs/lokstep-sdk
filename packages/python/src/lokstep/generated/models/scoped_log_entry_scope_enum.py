from typing import Literal

ScopedLogEntryScopeEnum = Literal["application", "organization", "platform"]

SCOPED_LOG_ENTRY_SCOPE_ENUM_VALUES: set[ScopedLogEntryScopeEnum] = {
    "application",
    "organization",
    "platform",
}


def check_scoped_log_entry_scope_enum(value: str) -> ScopedLogEntryScopeEnum:
    if value in SCOPED_LOG_ENTRY_SCOPE_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SCOPED_LOG_ENTRY_SCOPE_ENUM_VALUES!r}"
    )
