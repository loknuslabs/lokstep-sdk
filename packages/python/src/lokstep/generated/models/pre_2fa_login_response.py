from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Pre2FALoginResponse")


@_attrs_define
class Pre2FALoginResponse:
    """
    Attributes:
        session_id (str):
        requires_2fa (bool):
        totp_enabled (bool):
        passkey_enabled (bool):
        backup_codes_available (bool):
        requires_2fa_setup (bool | Unset):  Default: False.
        totp_available (bool | Unset):
        passkey_available (bool | Unset):
        remember_device_available (bool | Unset):
    """

    session_id: str
    requires_2fa: bool
    totp_enabled: bool
    passkey_enabled: bool
    backup_codes_available: bool
    requires_2fa_setup: bool | Unset = False
    totp_available: bool | Unset = UNSET
    passkey_available: bool | Unset = UNSET
    remember_device_available: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        session_id = self.session_id

        requires_2fa = self.requires_2fa

        totp_enabled = self.totp_enabled

        passkey_enabled = self.passkey_enabled

        backup_codes_available = self.backup_codes_available

        requires_2fa_setup = self.requires_2fa_setup

        totp_available = self.totp_available

        passkey_available = self.passkey_available

        remember_device_available = self.remember_device_available

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "session_id": session_id,
                "requires_2fa": requires_2fa,
                "totp_enabled": totp_enabled,
                "passkey_enabled": passkey_enabled,
                "backup_codes_available": backup_codes_available,
            }
        )
        if requires_2fa_setup is not UNSET:
            field_dict["requires_2fa_setup"] = requires_2fa_setup
        if totp_available is not UNSET:
            field_dict["totp_available"] = totp_available
        if passkey_available is not UNSET:
            field_dict["passkey_available"] = passkey_available
        if remember_device_available is not UNSET:
            field_dict["remember_device_available"] = remember_device_available

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        session_id = d.pop("session_id")

        requires_2fa = d.pop("requires_2fa")

        totp_enabled = d.pop("totp_enabled")

        passkey_enabled = d.pop("passkey_enabled")

        backup_codes_available = d.pop("backup_codes_available")

        requires_2fa_setup = d.pop("requires_2fa_setup", UNSET)

        totp_available = d.pop("totp_available", UNSET)

        passkey_available = d.pop("passkey_available", UNSET)

        remember_device_available = d.pop("remember_device_available", UNSET)

        pre_2fa_login_response = cls(
            session_id=session_id,
            requires_2fa=requires_2fa,
            totp_enabled=totp_enabled,
            passkey_enabled=passkey_enabled,
            backup_codes_available=backup_codes_available,
            requires_2fa_setup=requires_2fa_setup,
            totp_available=totp_available,
            passkey_available=passkey_available,
            remember_device_available=remember_device_available,
        )

        pre_2fa_login_response.additional_properties = d
        return pre_2fa_login_response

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
