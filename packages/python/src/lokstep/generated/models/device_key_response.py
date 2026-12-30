from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DeviceKeyResponse")


@_attrs_define
class DeviceKeyResponse:
    """
    Attributes:
        id (int): For `auth/remembered-devices/{id}`.
        device_key (str): Keep behind the device's own lock. Not shown again.
        expires_at (datetime.datetime):
    """

    id: int
    device_key: str
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        device_key = self.device_key

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "device_key": device_key,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        device_key = d.pop("device_key")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        device_key_response = cls(
            id=id,
            device_key=device_key,
            expires_at=expires_at,
        )

        device_key_response.additional_properties = d
        return device_key_response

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
