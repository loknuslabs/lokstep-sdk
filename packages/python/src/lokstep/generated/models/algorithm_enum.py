from typing import Literal

AlgorithmEnum = Literal["sha256"]

ALGORITHM_ENUM_VALUES: set[AlgorithmEnum] = {
    "sha256",
}


def check_algorithm_enum(value: str) -> AlgorithmEnum:
    if value in ALGORITHM_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ALGORITHM_ENUM_VALUES!r}")
