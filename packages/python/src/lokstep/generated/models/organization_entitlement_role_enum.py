from typing import Literal

OrganizationEntitlementRoleEnum = Literal["admin", "developer", "owner", "viewer"]

ORGANIZATION_ENTITLEMENT_ROLE_ENUM_VALUES: set[OrganizationEntitlementRoleEnum] = {
    "admin",
    "developer",
    "owner",
    "viewer",
}


def check_organization_entitlement_role_enum(value: str) -> OrganizationEntitlementRoleEnum:
    if value in ORGANIZATION_ENTITLEMENT_ROLE_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ORGANIZATION_ENTITLEMENT_ROLE_ENUM_VALUES!r}"
    )
