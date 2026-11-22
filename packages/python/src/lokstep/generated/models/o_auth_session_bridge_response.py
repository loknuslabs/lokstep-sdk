from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset


T = TypeVar("T", bound="OAuthSessionBridgeResponse")


@_attrs_define
class OAuthSessionBridgeResponse:
    """JWT pair or pre-2FA session after OAuth (same shape as password login).

    Attributes:
        requires_2fa (bool):
        access_token (str | Unset):
        refresh_token (str | Unset):
        session_id (str | Unset):
        totp_enabled (bool | Unset):
        passkey_enabled (bool | Unset):
        backup_codes_available (bool | Unset):
    """

    requires_2fa: bool
    access_token: str | Unset = UNSET
    refresh_token: str | Unset = UNSET
    session_id: str | Unset = UNSET
    totp_enabled: bool | Unset = UNSET
    passkey_enabled: bool | Unset = UNSET
    backup_codes_available: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        requires_2fa = self.requires_2fa

        access_token = self.access_token

        refresh_token = self.refresh_token

        session_id = self.session_id

        totp_enabled = self.totp_enabled

        passkey_enabled = self.passkey_enabled

        backup_codes_available = self.backup_codes_available

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "requires_2fa": requires_2fa,
            }
        )
        if access_token is not UNSET:
            field_dict["access_token"] = access_token
        if refresh_token is not UNSET:
            field_dict["refresh_token"] = refresh_token
        if session_id is not UNSET:
            field_dict["session_id"] = session_id
        if totp_enabled is not UNSET:
            field_dict["totp_enabled"] = totp_enabled
        if passkey_enabled is not UNSET:
            field_dict["passkey_enabled"] = passkey_enabled
        if backup_codes_available is not UNSET:
            field_dict["backup_codes_available"] = backup_codes_available

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        requires_2fa = d.pop("requires_2fa")

        access_token = d.pop("access_token", UNSET)

        refresh_token = d.pop("refresh_token", UNSET)

        session_id = d.pop("session_id", UNSET)

        totp_enabled = d.pop("totp_enabled", UNSET)

        passkey_enabled = d.pop("passkey_enabled", UNSET)

        backup_codes_available = d.pop("backup_codes_available", UNSET)

        o_auth_session_bridge_response = cls(
            requires_2fa=requires_2fa,
            access_token=access_token,
            refresh_token=refresh_token,
            session_id=session_id,
            totp_enabled=totp_enabled,
            passkey_enabled=passkey_enabled,
            backup_codes_available=backup_codes_available,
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
