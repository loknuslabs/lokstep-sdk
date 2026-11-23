from typing import Literal

ExpirationPolicyEnum = Literal["fixed_days", "never", "per_license"]

EXPIRATION_POLICY_ENUM_VALUES: set[ExpirationPolicyEnum] = {
    "fixed_days",
    "never",
    "per_license",
}


def check_expiration_policy_enum(value: str) -> ExpirationPolicyEnum:
    if value in EXPIRATION_POLICY_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {EXPIRATION_POLICY_ENUM_VALUES!r}"
    )
