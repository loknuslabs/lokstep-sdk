from typing import Literal

TrackEnum = Literal["beta", "dev", "stable"]

TRACK_ENUM_VALUES: set[TrackEnum] = {
    "beta",
    "dev",
    "stable",
}


def check_track_enum(value: str) -> TrackEnum:
    if value in TRACK_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRACK_ENUM_VALUES!r}")
