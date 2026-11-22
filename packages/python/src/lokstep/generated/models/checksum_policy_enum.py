from typing import Literal

ChecksumPolicyEnum = Literal["allow_any", "strict"]

CHECKSUM_POLICY_ENUM_VALUES: set[ChecksumPolicyEnum] = {
    "allow_any",
    "strict",
}


def check_checksum_policy_enum(value: str) -> ChecksumPolicyEnum:
    if value in CHECKSUM_POLICY_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHECKSUM_POLICY_ENUM_VALUES!r}")
