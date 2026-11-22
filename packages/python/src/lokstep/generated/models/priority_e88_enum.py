from typing import Literal

PriorityE88Enum = Literal["critical", "high", "low", "medium"]

PRIORITY_E88_ENUM_VALUES: set[PriorityE88Enum] = {
    "critical",
    "high",
    "low",
    "medium",
}


def check_priority_e88_enum(value: str) -> PriorityE88Enum:
    if value in PRIORITY_E88_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRIORITY_E88_ENUM_VALUES!r}")
