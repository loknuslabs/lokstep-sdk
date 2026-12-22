from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RuntimeLatestBuild")


@_attrs_define
class RuntimeLatestBuild:
    """
    Attributes:
        build_id (UUID):
        version (str):
        release_link (str):
        released_at (datetime.datetime):
    """

    build_id: UUID
    version: str
    release_link: str
    released_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build_id = str(self.build_id)

        version = self.version

        release_link = self.release_link

        released_at = self.released_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "build_id": build_id,
                "version": version,
                "release_link": release_link,
                "released_at": released_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        build_id = UUID(d.pop("build_id"))

        version = d.pop("version")

        release_link = d.pop("release_link")

        released_at = datetime.datetime.fromisoformat(d.pop("released_at"))

        runtime_latest_build = cls(
            build_id=build_id,
            version=version,
            release_link=release_link,
            released_at=released_at,
        )

        runtime_latest_build.additional_properties = d
        return runtime_latest_build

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
