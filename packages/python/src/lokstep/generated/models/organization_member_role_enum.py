from typing import Literal

OrganizationMemberRoleEnum = Literal["admin", "developer", "owner", "viewer"]

ORGANIZATION_MEMBER_ROLE_ENUM_VALUES: set[OrganizationMemberRoleEnum] = {
    "admin",
    "developer",
    "owner",
    "viewer",
}


def check_organization_member_role_enum(value: str) -> OrganizationMemberRoleEnum:
    if value in ORGANIZATION_MEMBER_ROLE_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ORGANIZATION_MEMBER_ROLE_ENUM_VALUES!r}"
    )
