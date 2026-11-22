from typing import Literal

KindEnum = Literal["documentation", "download", "github", "other", "package"]

KIND_ENUM_VALUES: set[KindEnum] = {
    "documentation",
    "download",
    "github",
    "other",
    "package",
}


def check_kind_enum(value: str) -> KindEnum:
    if value in KIND_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {KIND_ENUM_VALUES!r}")
