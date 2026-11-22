from typing import Literal

BetaInvitationStatusEnum = Literal["accepted", "expired", "pending", "revoked"]

BETA_INVITATION_STATUS_ENUM_VALUES: set[BetaInvitationStatusEnum] = {
    "accepted",
    "expired",
    "pending",
    "revoked",
}


def check_beta_invitation_status_enum(value: str) -> BetaInvitationStatusEnum:
    if value in BETA_INVITATION_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BETA_INVITATION_STATUS_ENUM_VALUES!r}"
    )
