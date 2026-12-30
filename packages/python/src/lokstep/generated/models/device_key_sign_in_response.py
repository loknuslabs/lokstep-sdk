from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DeviceKeySignInResponse")


@_attrs_define
class DeviceKeySignInResponse:
    """
    Attributes:
        access_token (str):
        refresh_token (str):
        requires_2fa (bool):
        device_key (str): Replaces the key that was sent. Save it before anything else.
        username (str):
    """

    access_token: str
    refresh_token: str
    requires_2fa: bool
    device_key: str
    username: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access_token = self.access_token

        refresh_token = self.refresh_token

        requires_2fa = self.requires_2fa

        device_key = self.device_key

        username = self.username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "access_token": access_token,
                "refresh_token": refresh_token,
                "requires_2fa": requires_2fa,
                "device_key": device_key,
                "username": username,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        access_token = d.pop("access_token")

        refresh_token = d.pop("refresh_token")

        requires_2fa = d.pop("requires_2fa")

        device_key = d.pop("device_key")

        username = d.pop("username")

        device_key_sign_in_response = cls(
            access_token=access_token,
            refresh_token=refresh_token,
            requires_2fa=requires_2fa,
            device_key=device_key,
            username=username,
        )

        device_key_sign_in_response.additional_properties = d
        return device_key_sign_in_response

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
