from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="TwoFactorStatusResponse")


@_attrs_define
class TwoFactorStatusResponse:
    """
    Attributes:
        is_enabled (bool):
        totp_enabled (bool):
        passkey_enabled (bool):
        totp_available (bool):
        passkey_available (bool):
    """

    is_enabled: bool
    totp_enabled: bool
    passkey_enabled: bool
    totp_available: bool
    passkey_available: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        totp_enabled = self.totp_enabled

        passkey_enabled = self.passkey_enabled

        totp_available = self.totp_available

        passkey_available = self.passkey_available

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "is_enabled": is_enabled,
                "totp_enabled": totp_enabled,
                "passkey_enabled": passkey_enabled,
                "totp_available": totp_available,
                "passkey_available": passkey_available,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_enabled = d.pop("is_enabled")

        totp_enabled = d.pop("totp_enabled")

        passkey_enabled = d.pop("passkey_enabled")

        totp_available = d.pop("totp_available")

        passkey_available = d.pop("passkey_available")

        two_factor_status_response = cls(
            is_enabled=is_enabled,
            totp_enabled=totp_enabled,
            passkey_enabled=passkey_enabled,
            totp_available=totp_available,
            passkey_available=passkey_available,
        )

        two_factor_status_response.additional_properties = d
        return two_factor_status_response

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
