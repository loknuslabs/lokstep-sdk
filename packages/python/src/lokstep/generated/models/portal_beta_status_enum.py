from typing import Literal

PortalBetaStatusEnum = Literal["closed", "full", "none", "open", "paused"]

PORTAL_BETA_STATUS_ENUM_VALUES: set[PortalBetaStatusEnum] = {
    "closed",
    "full",
    "none",
    "open",
    "paused",
}


def check_portal_beta_status_enum(value: str) -> PortalBetaStatusEnum:
    if value in PORTAL_BETA_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PORTAL_BETA_STATUS_ENUM_VALUES!r}"
    )
