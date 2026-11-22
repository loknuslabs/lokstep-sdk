from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID


T = TypeVar("T", bound="CompatibilityObj")


@_attrs_define
class CompatibilityObj:
    """
    Attributes:
        client_build (UUID):
        server_build (UUID):
        compatible (bool):
    """

    client_build: UUID
    server_build: UUID
    compatible: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_build = str(self.client_build)

        server_build = str(self.server_build)

        compatible = self.compatible

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "client_build": client_build,
                "server_build": server_build,
                "compatible": compatible,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_build = UUID(d.pop("client_build"))

        server_build = UUID(d.pop("server_build"))

        compatible = d.pop("compatible")

        compatibility_obj = cls(
            client_build=client_build,
            server_build=server_build,
            compatible=compatible,
        )

        compatibility_obj.additional_properties = d
        return compatibility_obj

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
