from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset


T = TypeVar("T", bound="AdminPasskeyAuthOptionsResponse")


@_attrs_define
class AdminPasskeyAuthOptionsResponse:
    """
    Attributes:
        challenge (str):
        rp_id (str):
        timeout (int):
        allow_credentials (Any | Unset):
    """

    challenge: str
    rp_id: str
    timeout: int
    allow_credentials: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        challenge = self.challenge

        rp_id = self.rp_id

        timeout = self.timeout

        allow_credentials = self.allow_credentials

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "challenge": challenge,
                "rp_id": rp_id,
                "timeout": timeout,
            }
        )
        if allow_credentials is not UNSET:
            field_dict["allow_credentials"] = allow_credentials

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        challenge = d.pop("challenge")

        rp_id = d.pop("rp_id")

        timeout = d.pop("timeout")

        allow_credentials = d.pop("allow_credentials", UNSET)

        admin_passkey_auth_options_response = cls(
            challenge=challenge,
            rp_id=rp_id,
            timeout=timeout,
            allow_credentials=allow_credentials,
        )

        admin_passkey_auth_options_response.additional_properties = d
        return admin_passkey_auth_options_response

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
