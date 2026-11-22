from typing import Literal

BetaFeedbackFeedbackTypeEnum = Literal[
    "bug",
    "compatibility",
    "feature_request",
    "general_feedback",
    "performance",
    "question",
    "usability",
]

BETA_FEEDBACK_FEEDBACK_TYPE_ENUM_VALUES: set[BetaFeedbackFeedbackTypeEnum] = {
    "bug",
    "compatibility",
    "feature_request",
    "general_feedback",
    "performance",
    "question",
    "usability",
}


def check_beta_feedback_feedback_type_enum(value: str) -> BetaFeedbackFeedbackTypeEnum:
    if value in BETA_FEEDBACK_FEEDBACK_TYPE_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BETA_FEEDBACK_FEEDBACK_TYPE_ENUM_VALUES!r}"
    )
