from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.portal_beta_status_enum import PortalBetaStatusEnum, check_portal_beta_status_enum

T = TypeVar("T", bound="PortalBeta")


@_attrs_define
class PortalBeta:
    """
    Attributes:
        status (PortalBetaStatusEnum): * `none` - The app has no beta
            * `open` - Anyone can join
            * `closed` - By invitation only
            * `full` - Open, without a free place
            * `paused` - Paused
        name (str): Blank when the app has no beta.
        joined (bool):
        can_join (bool): Joining gives the caller a place, or the license that a member is still missing.
        needs_payment (bool): The caller has to buy their license. Invited testers never do.
    """

    status: PortalBetaStatusEnum
    name: str
    joined: bool
    can_join: bool
    needs_payment: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        name = self.name

        joined = self.joined

        can_join = self.can_join

        needs_payment = self.needs_payment

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "name": name,
                "joined": joined,
                "can_join": can_join,
                "needs_payment": needs_payment,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_portal_beta_status_enum(d.pop("status"))

        name = d.pop("name")

        joined = d.pop("joined")

        can_join = d.pop("can_join")

        needs_payment = d.pop("needs_payment")

        portal_beta = cls(
            status=status,
            name=name,
            joined=joined,
            can_join=can_join,
            needs_payment=needs_payment,
        )

        portal_beta.additional_properties = d
        return portal_beta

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
