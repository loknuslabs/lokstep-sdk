from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RuntimeRelease")


@_attrs_define
class RuntimeRelease:
    """
    Attributes:
        version (str):
        release_notes (str):
        release_link (str):
        released_at (datetime.datetime):
    """

    version: str
    release_notes: str
    release_link: str
    released_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        release_notes = self.release_notes

        release_link = self.release_link

        released_at = self.released_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "release_notes": release_notes,
                "release_link": release_link,
                "released_at": released_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        release_notes = d.pop("release_notes")

        release_link = d.pop("release_link")

        released_at = datetime.datetime.fromisoformat(d.pop("released_at"))

        runtime_release = cls(
            version=version,
            release_notes=release_notes,
            release_link=release_link,
            released_at=released_at,
        )

        runtime_release.additional_properties = d
        return runtime_release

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
