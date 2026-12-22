from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PolicyRevision")


@_attrs_define
class PolicyRevision:
    """
    Attributes:
        id (UUID):
        node_id (UUID):
        scope_key (str):
        revision (int):
        previous (Any):
        new (Any):
        changed_by (None | str):
        changed_at (datetime.datetime):
    """

    id: UUID
    node_id: UUID
    scope_key: str
    revision: int
    previous: Any
    new: Any
    changed_by: None | str
    changed_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        node_id = str(self.node_id)

        scope_key = self.scope_key

        revision = self.revision

        previous = self.previous

        new = self.new

        changed_by: None | str
        changed_by = self.changed_by

        changed_at = self.changed_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "node_id": node_id,
                "scope_key": scope_key,
                "revision": revision,
                "previous": previous,
                "new": new,
                "changed_by": changed_by,
                "changed_at": changed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        node_id = UUID(d.pop("node_id"))

        scope_key = d.pop("scope_key")

        revision = d.pop("revision")

        previous = d.pop("previous")

        new = d.pop("new")

        def _parse_changed_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        changed_by = _parse_changed_by(d.pop("changed_by"))

        changed_at = datetime.datetime.fromisoformat(d.pop("changed_at"))

        policy_revision = cls(
            id=id,
            node_id=node_id,
            scope_key=scope_key,
            revision=revision,
            previous=previous,
            new=new,
            changed_by=changed_by,
            changed_at=changed_at,
        )

        policy_revision.additional_properties = d
        return policy_revision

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
