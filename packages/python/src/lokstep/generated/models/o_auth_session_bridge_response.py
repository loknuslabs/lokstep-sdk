from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="OAuthSessionBridgeResponse")


@_attrs_define
class OAuthSessionBridgeResponse:
    """JWT pair after OAuth. Social login never requires a lokdown 2FA step.

    Attributes:
        requires_2fa (bool):
        access_token (str):
        refresh_token (str):
    """

    requires_2fa: bool
    access_token: str
    refresh_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        requires_2fa = self.requires_2fa

        access_token = self.access_token

        refresh_token = self.refresh_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "requires_2fa": requires_2fa,
                "access_token": access_token,
                "refresh_token": refresh_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        requires_2fa = d.pop("requires_2fa")

        access_token = d.pop("access_token")

        refresh_token = d.pop("refresh_token")

        o_auth_session_bridge_response = cls(
            requires_2fa=requires_2fa,
            access_token=access_token,
            refresh_token=refresh_token,
        )

        o_auth_session_bridge_response.additional_properties = d
        return o_auth_session_bridge_response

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
