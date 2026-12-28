from typing import Literal

PortalLicenseStatusEnum = Literal["active", "disabled", "expired", "terms_required"]

PORTAL_LICENSE_STATUS_ENUM_VALUES: set[PortalLicenseStatusEnum] = {
    "active",
    "disabled",
    "expired",
    "terms_required",
}


def check_portal_license_status_enum(value: str) -> PortalLicenseStatusEnum:
    if value in PORTAL_LICENSE_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PORTAL_LICENSE_STATUS_ENUM_VALUES!r}"
    )
