from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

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
    """

    session_id: str
    requires_2fa: bool
    totp_enabled: bool
    passkey_enabled: bool
    backup_codes_available: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        session_id = self.session_id

        requires_2fa = self.requires_2fa

        totp_enabled = self.totp_enabled

        passkey_enabled = self.passkey_enabled

        backup_codes_available = self.backup_codes_available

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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        session_id = d.pop("session_id")

        requires_2fa = d.pop("requires_2fa")

        totp_enabled = d.pop("totp_enabled")

        passkey_enabled = d.pop("passkey_enabled")

        backup_codes_available = d.pop("backup_codes_available")

        pre_2fa_login_response = cls(
            session_id=session_id,
            requires_2fa=requires_2fa,
            totp_enabled=totp_enabled,
            passkey_enabled=passkey_enabled,
            backup_codes_available=backup_codes_available,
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
