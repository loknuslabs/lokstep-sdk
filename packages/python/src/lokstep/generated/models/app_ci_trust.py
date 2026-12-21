from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AppCITrust")


@_attrs_define
class AppCITrust:
    """
    Attributes:
        id (UUID):
        repository (UUID):
        repository_full_name (str):
        allowed_refs (Any):
        allowed_workflows (Any):
        allowed_channels (Any):
        pinned_repository_id (None | str):
        pinned_repository_owner_id (None | str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
    """

    id: UUID
    repository: UUID
    repository_full_name: str
    allowed_refs: Any
    allowed_workflows: Any
    allowed_channels: Any
    pinned_repository_id: None | str
    pinned_repository_owner_id: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        repository = str(self.repository)

        repository_full_name = self.repository_full_name

        allowed_refs = self.allowed_refs

        allowed_workflows = self.allowed_workflows

        allowed_channels = self.allowed_channels

        pinned_repository_id: None | str
        pinned_repository_id = self.pinned_repository_id

        pinned_repository_owner_id: None | str
        pinned_repository_owner_id = self.pinned_repository_owner_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "repository": repository,
                "repository_full_name": repository_full_name,
                "allowed_refs": allowed_refs,
                "allowed_workflows": allowed_workflows,
                "allowed_channels": allowed_channels,
                "pinned_repository_id": pinned_repository_id,
                "pinned_repository_owner_id": pinned_repository_owner_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        repository = UUID(d.pop("repository"))

        repository_full_name = d.pop("repository_full_name")

        allowed_refs = d.pop("allowed_refs")

        allowed_workflows = d.pop("allowed_workflows")

        allowed_channels = d.pop("allowed_channels")

        def _parse_pinned_repository_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pinned_repository_id = _parse_pinned_repository_id(d.pop("pinned_repository_id"))

        def _parse_pinned_repository_owner_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pinned_repository_owner_id = _parse_pinned_repository_owner_id(
            d.pop("pinned_repository_owner_id")
        )

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        app_ci_trust = cls(
            id=id,
            repository=repository,
            repository_full_name=repository_full_name,
            allowed_refs=allowed_refs,
            allowed_workflows=allowed_workflows,
            allowed_channels=allowed_channels,
            pinned_repository_id=pinned_repository_id,
            pinned_repository_owner_id=pinned_repository_owner_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        app_ci_trust.additional_properties = d
        return app_ci_trust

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
