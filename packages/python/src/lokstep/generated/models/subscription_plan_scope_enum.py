from typing import Literal

SubscriptionPlanScopeEnum = Literal["application", "organization"]

SUBSCRIPTION_PLAN_SCOPE_ENUM_VALUES: set[SubscriptionPlanScopeEnum] = {
    "application",
    "organization",
}


def check_subscription_plan_scope_enum(value: str) -> SubscriptionPlanScopeEnum:
    if value in SUBSCRIPTION_PLAN_SCOPE_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUBSCRIPTION_PLAN_SCOPE_ENUM_VALUES!r}"
    )
