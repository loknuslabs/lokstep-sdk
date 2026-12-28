from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DeviceApprovalStartResponse")


@_attrs_define
class DeviceApprovalStartResponse:
    """
    Attributes:
        code (str): Short code to show on the new device.
        device_secret (str): Keep on the new device and never display it.
        qr_code (str): Base64 PNG.
        approval_url (str):
        expires_in (int): Seconds.
        interval (int): Seconds to wait between status checks.
    """

    code: str
    device_secret: str
    qr_code: str
    approval_url: str
    expires_in: int
    interval: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        device_secret = self.device_secret

        qr_code = self.qr_code

        approval_url = self.approval_url

        expires_in = self.expires_in

        interval = self.interval

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "device_secret": device_secret,
                "qr_code": qr_code,
                "approval_url": approval_url,
                "expires_in": expires_in,
                "interval": interval,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        device_secret = d.pop("device_secret")

        qr_code = d.pop("qr_code")

        approval_url = d.pop("approval_url")

        expires_in = d.pop("expires_in")

        interval = d.pop("interval")

        device_approval_start_response = cls(
            code=code,
            device_secret=device_secret,
            qr_code=qr_code,
            approval_url=approval_url,
            expires_in=expires_in,
            interval=interval,
        )

        device_approval_start_response.additional_properties = d
        return device_approval_start_response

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
