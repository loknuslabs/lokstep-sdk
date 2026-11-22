from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast


T = TypeVar("T", bound="StaffLoginSetupCompleteResponse")


@_attrs_define
class StaffLoginSetupCompleteResponse:
    """
    Attributes:
        access_token (str):
        refresh_token (str):
        requires_2fa (bool):
        message (str | Unset):
        backup_codes (list[str] | Unset): Present only after TOTP setup. Passkey enrollment does not generate backup
            codes.
    """

    access_token: str
    refresh_token: str
    requires_2fa: bool
    message: str | Unset = UNSET
    backup_codes: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access_token = self.access_token

        refresh_token = self.refresh_token

        requires_2fa = self.requires_2fa

        message = self.message

        backup_codes: list[str] | Unset = UNSET
        if not isinstance(self.backup_codes, Unset):
            backup_codes = self.backup_codes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "access_token": access_token,
                "refresh_token": refresh_token,
                "requires_2fa": requires_2fa,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if backup_codes is not UNSET:
            field_dict["backup_codes"] = backup_codes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        access_token = d.pop("access_token")

        refresh_token = d.pop("refresh_token")

        requires_2fa = d.pop("requires_2fa")

        message = d.pop("message", UNSET)

        backup_codes = cast(list[str], d.pop("backup_codes", UNSET))

        staff_login_setup_complete_response = cls(
            access_token=access_token,
            refresh_token=refresh_token,
            requires_2fa=requires_2fa,
            message=message,
            backup_codes=backup_codes,
        )

        staff_login_setup_complete_response.additional_properties = d
        return staff_login_setup_complete_response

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
