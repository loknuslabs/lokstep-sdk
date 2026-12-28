from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.remember_device_transport_enum import (
    RememberDeviceTransportEnum,
    check_remember_device_transport_enum,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenVerify2FARequestRequest")


@_attrs_define
class TokenVerify2FARequestRequest:
    """Options for skipping two-factor on this device at later sign-ins.

    Attributes:
        session_id (str):
        device_name (str | Unset): Name shown in the session list. Defaults to browser and platform.
        remember_device (bool | Unset): Skip the two-factor step on this device next time. Default: False.
        remember_device_transport (RememberDeviceTransportEnum | Unset): * `cookie` - cookie
            * `body` - body Default: 'cookie'.
        totp_token (str | Unset):
        passkey_response (Any | Unset):
        backup_code (str | Unset):
    """

    session_id: str
    device_name: str | Unset = UNSET
    remember_device: bool | Unset = False
    remember_device_transport: RememberDeviceTransportEnum | Unset = "cookie"
    totp_token: str | Unset = UNSET
    passkey_response: Any | Unset = UNSET
    backup_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        session_id = self.session_id

        device_name = self.device_name

        remember_device = self.remember_device

        remember_device_transport: str | Unset = UNSET
        if not isinstance(self.remember_device_transport, Unset):
            remember_device_transport = self.remember_device_transport

        totp_token = self.totp_token

        passkey_response = self.passkey_response

        backup_code = self.backup_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "session_id": session_id,
            }
        )
        if device_name is not UNSET:
            field_dict["device_name"] = device_name
        if remember_device is not UNSET:
            field_dict["remember_device"] = remember_device
        if remember_device_transport is not UNSET:
            field_dict["remember_device_transport"] = remember_device_transport
        if totp_token is not UNSET:
            field_dict["totp_token"] = totp_token
        if passkey_response is not UNSET:
            field_dict["passkey_response"] = passkey_response
        if backup_code is not UNSET:
            field_dict["backup_code"] = backup_code

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("session_id", (None, str(self.session_id).encode(), "text/plain")))

        if not isinstance(self.device_name, Unset):
            files.append(("device_name", (None, str(self.device_name).encode(), "text/plain")))

        if not isinstance(self.remember_device, Unset):
            files.append(
                ("remember_device", (None, str(self.remember_device).encode(), "text/plain"))
            )

        if not isinstance(self.remember_device_transport, Unset):
            files.append(
                (
                    "remember_device_transport",
                    (None, str(self.remember_device_transport).encode(), "text/plain"),
                )
            )

        if not isinstance(self.totp_token, Unset):
            files.append(("totp_token", (None, str(self.totp_token).encode(), "text/plain")))

        if not isinstance(self.passkey_response, Unset):
            files.append(
                ("passkey_response", (None, str(self.passkey_response).encode(), "text/plain"))
            )

        if not isinstance(self.backup_code, Unset):
            files.append(("backup_code", (None, str(self.backup_code).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        session_id = d.pop("session_id")

        device_name = d.pop("device_name", UNSET)

        remember_device = d.pop("remember_device", UNSET)

        _remember_device_transport = d.pop("remember_device_transport", UNSET)
        remember_device_transport: RememberDeviceTransportEnum | Unset
        if isinstance(_remember_device_transport, Unset):
            remember_device_transport = UNSET
        else:
            remember_device_transport = check_remember_device_transport_enum(
                _remember_device_transport
            )

        totp_token = d.pop("totp_token", UNSET)

        passkey_response = d.pop("passkey_response", UNSET)

        backup_code = d.pop("backup_code", UNSET)

        token_verify_2fa_request_request = cls(
            session_id=session_id,
            device_name=device_name,
            remember_device=remember_device,
            remember_device_transport=remember_device_transport,
            totp_token=totp_token,
            passkey_response=passkey_response,
            backup_code=backup_code,
        )

        token_verify_2fa_request_request.additional_properties = d
        return token_verify_2fa_request_request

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
