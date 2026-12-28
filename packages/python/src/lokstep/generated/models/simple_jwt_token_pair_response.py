from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SimpleJwtTokenPairResponse")


@_attrs_define
class SimpleJwtTokenPairResponse:
    """
    Attributes:
        access (str):
        refresh (str):
        requires_2fa (bool):
        device_token (str | Unset): Present once, only when `remember_device_transport` is `body`.
    """

    access: str
    refresh: str
    requires_2fa: bool
    device_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access = self.access

        refresh = self.refresh

        requires_2fa = self.requires_2fa

        device_token = self.device_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "access": access,
                "refresh": refresh,
                "requires_2fa": requires_2fa,
            }
        )
        if device_token is not UNSET:
            field_dict["device_token"] = device_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        access = d.pop("access")

        refresh = d.pop("refresh")

        requires_2fa = d.pop("requires_2fa")

        device_token = d.pop("device_token", UNSET)

        simple_jwt_token_pair_response = cls(
            access=access,
            refresh=refresh,
            requires_2fa=requires_2fa,
            device_token=device_token,
        )

        simple_jwt_token_pair_response.additional_properties = d
        return simple_jwt_token_pair_response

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
