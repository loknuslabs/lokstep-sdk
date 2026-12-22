from typing import Literal

PlatformEnum = Literal[
    "android",
    "docker",
    "ios",
    "linux",
    "linux_arch",
    "linux_deb",
    "macos_intel",
    "macos_silicon",
    "web",
    "windows",
]

PLATFORM_ENUM_VALUES: set[PlatformEnum] = {
    "android",
    "docker",
    "ios",
    "linux",
    "linux_arch",
    "linux_deb",
    "macos_intel",
    "macos_silicon",
    "web",
    "windows",
}


def check_platform_enum(value: str) -> PlatformEnum:
    if value in PLATFORM_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PLATFORM_ENUM_VALUES!r}")
