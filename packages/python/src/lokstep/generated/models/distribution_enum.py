from typing import Literal

DistributionEnum = Literal["docker", "electron", "play"]

DISTRIBUTION_ENUM_VALUES: set[DistributionEnum] = {
    "docker",
    "electron",
    "play",
}


def check_distribution_enum(value: str) -> DistributionEnum:
    if value in DISTRIBUTION_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DISTRIBUTION_ENUM_VALUES!r}")
