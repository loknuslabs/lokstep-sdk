from typing import Literal

EnabledSourcesEnum = Literal["beta_feedback", "feature_request", "feedback_item"]

ENABLED_SOURCES_ENUM_VALUES: set[EnabledSourcesEnum] = {
    "beta_feedback",
    "feature_request",
    "feedback_item",
}


def check_enabled_sources_enum(value: str) -> EnabledSourcesEnum:
    if value in ENABLED_SOURCES_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENABLED_SOURCES_ENUM_VALUES!r}")
