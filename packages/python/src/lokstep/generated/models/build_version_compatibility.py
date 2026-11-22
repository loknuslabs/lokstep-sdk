from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime


T = TypeVar("T", bound="BuildVersionCompatibility")


@_attrs_define
class BuildVersionCompatibility:
    """
    Attributes:
        created_at (datetime.datetime):
        server_version (str | Unset):  Default: ''.
        client_version (str | Unset):  Default: ''.
    """

    created_at: datetime.datetime
    server_version: str | Unset = ""
    client_version: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        server_version = self.server_version

        client_version = self.client_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
            }
        )
        if server_version is not UNSET:
            field_dict["server_version"] = server_version
        if client_version is not UNSET:
            field_dict["client_version"] = client_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        server_version = d.pop("server_version", UNSET)

        client_version = d.pop("client_version", UNSET)

        build_version_compatibility = cls(
            created_at=created_at,
            server_version=server_version,
            client_version=client_version,
        )

        build_version_compatibility.additional_properties = d
        return build_version_compatibility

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
