from typing import Literal

MyInvitationKindEnum = Literal["app", "organization"]

MY_INVITATION_KIND_ENUM_VALUES: set[MyInvitationKindEnum] = {
    "app",
    "organization",
}


def check_my_invitation_kind_enum(value: str) -> MyInvitationKindEnum:
    if value in MY_INVITATION_KIND_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {MY_INVITATION_KIND_ENUM_VALUES!r}"
    )
