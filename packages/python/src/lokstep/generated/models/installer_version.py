from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="InstallerVersion")


@_attrs_define
class InstallerVersion:
    """
    Attributes:
        version (str):
        channel (str):
        released_at (datetime.datetime):
        image_digest (str): Digest for every architecture together. Empty when unknown.
    """

    version: str
    channel: str
    released_at: datetime.datetime
    image_digest: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        channel = self.channel

        released_at = self.released_at.isoformat()

        image_digest = self.image_digest

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "channel": channel,
                "released_at": released_at,
                "image_digest": image_digest,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        channel = d.pop("channel")

        released_at = datetime.datetime.fromisoformat(d.pop("released_at"))

        image_digest = d.pop("image_digest")

        installer_version = cls(
            version=version,
            channel=channel,
            released_at=released_at,
            image_digest=image_digest,
        )

        installer_version.additional_properties = d
        return installer_version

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
