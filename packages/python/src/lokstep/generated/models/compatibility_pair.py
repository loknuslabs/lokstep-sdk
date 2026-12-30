from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CompatibilityPair")


@_attrs_define
class CompatibilityPair:
    """The same with its id. Apart, because released SDKs refuse fields they don't know.

    Attributes:
        id (int):
        server_version (str):
        client_version (str):
        created_at (datetime.datetime):
    """

    id: int
    server_version: str
    client_version: str
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        server_version = self.server_version

        client_version = self.client_version

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "server_version": server_version,
                "client_version": client_version,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        server_version = d.pop("server_version")

        client_version = d.pop("client_version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        compatibility_pair = cls(
            id=id,
            server_version=server_version,
            client_version=client_version,
            created_at=created_at,
        )

        compatibility_pair.additional_properties = d
        return compatibility_pair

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
