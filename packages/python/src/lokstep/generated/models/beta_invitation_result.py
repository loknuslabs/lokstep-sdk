from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.beta_invitation import BetaInvitation


T = TypeVar("T", bound="BetaInvitationResult")


@_attrs_define
class BetaInvitationResult:
    """What became of one address.

    Attributes:
        email (str):
        invited (bool):
        code (str): Why it failed: `already_invited`, `beta_full`, `invitation_limit`, `mail_limit`, `invalid` or
            another one. Empty when invited.
        detail (str): The same as a sentence.
        invitation (BetaInvitation | None):
    """

    email: str
    invited: bool
    code: str
    detail: str
    invitation: BetaInvitation | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.beta_invitation import BetaInvitation  # noqa: PLC0415

        email = self.email

        invited = self.invited

        code = self.code

        detail = self.detail

        invitation: dict[str, Any] | None
        if isinstance(self.invitation, BetaInvitation):
            invitation = self.invitation.to_dict()
        else:
            invitation = self.invitation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "invited": invited,
                "code": code,
                "detail": detail,
                "invitation": invitation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.beta_invitation import BetaInvitation  # noqa: PLC0415

        d = dict(src_dict)
        email = d.pop("email")

        invited = d.pop("invited")

        code = d.pop("code")

        detail = d.pop("detail")

        def _parse_invitation(data: object) -> BetaInvitation | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                invitation_type_1 = BetaInvitation.from_dict(data)

                return invitation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BetaInvitation | None, data)

        invitation = _parse_invitation(d.pop("invitation"))

        beta_invitation_result = cls(
            email=email,
            invited=invited,
            code=code,
            detail=detail,
            invitation=invitation,
        )

        beta_invitation_result.additional_properties = d
        return beta_invitation_result

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
