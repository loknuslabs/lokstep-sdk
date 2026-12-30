from typing import Literal

HomeAttentionKindEnum = Literal[
    "beta_feedback_new",
    "beta_invitations_expiring",
    "feature_requests_open",
    "feedback_open",
    "my_invitations",
    "my_licenses_need_terms",
    "my_tasks",
    "payments_failed",
    "tickets_open",
]

HOME_ATTENTION_KIND_ENUM_VALUES: set[HomeAttentionKindEnum] = {
    "beta_feedback_new",
    "beta_invitations_expiring",
    "feature_requests_open",
    "feedback_open",
    "my_invitations",
    "my_licenses_need_terms",
    "my_tasks",
    "payments_failed",
    "tickets_open",
}


def check_home_attention_kind_enum(value: str) -> HomeAttentionKindEnum:
    if value in HOME_ATTENTION_KIND_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {HOME_ATTENTION_KIND_ENUM_VALUES!r}"
    )
