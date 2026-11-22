from typing import Literal

FeedbackTypeCb4Enum = Literal["feature_request", "feedback", "support"]

FEEDBACK_TYPE_CB_4_ENUM_VALUES: set[FeedbackTypeCb4Enum] = {
    "feature_request",
    "feedback",
    "support",
}


def check_feedback_type_cb_4_enum(value: str) -> FeedbackTypeCb4Enum:
    if value in FEEDBACK_TYPE_CB_4_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FEEDBACK_TYPE_CB_4_ENUM_VALUES!r}"
    )
