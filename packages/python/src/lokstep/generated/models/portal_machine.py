from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PortalMachine")


@_attrs_define
class PortalMachine:
    """
    Attributes:
        id (str): The first eight characters of the machine's ID.
        channel (str):
        is_blocked (bool): An administrator stopped this machine.
        activated_at (datetime.datetime):
        last_seen (datetime.datetime):
    """

    id: str
    channel: str
    is_blocked: bool
    activated_at: datetime.datetime
    last_seen: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        channel = self.channel

        is_blocked = self.is_blocked

        activated_at = self.activated_at.isoformat()

        last_seen = self.last_seen.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel": channel,
                "is_blocked": is_blocked,
                "activated_at": activated_at,
                "last_seen": last_seen,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        channel = d.pop("channel")

        is_blocked = d.pop("is_blocked")

        activated_at = datetime.datetime.fromisoformat(d.pop("activated_at"))

        last_seen = datetime.datetime.fromisoformat(d.pop("last_seen"))

        portal_machine = cls(
            id=id,
            channel=channel,
            is_blocked=is_blocked,
            activated_at=activated_at,
            last_seen=last_seen,
        )

        portal_machine.additional_properties = d
        return portal_machine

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
