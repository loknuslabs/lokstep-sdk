from typing import Literal

AppEntitlementRoleEnum = Literal["admin", "beta_tester", "developer", "user"]

APP_ENTITLEMENT_ROLE_ENUM_VALUES: set[AppEntitlementRoleEnum] = {
    "admin",
    "beta_tester",
    "developer",
    "user",
}


def check_app_entitlement_role_enum(value: str) -> AppEntitlementRoleEnum:
    if value in APP_ENTITLEMENT_ROLE_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {APP_ENTITLEMENT_ROLE_ENUM_VALUES!r}"
    )
