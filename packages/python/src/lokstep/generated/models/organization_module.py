from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="OrganizationModule")


@_attrs_define
class OrganizationModule:
    """
    Attributes:
        id (UUID):
        organization (UUID):
        module (UUID):
        enabled_at (datetime.datetime):
        enabled (bool | Unset):
    """

    id: UUID
    organization: UUID
    module: UUID
    enabled_at: datetime.datetime
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        organization = str(self.organization)

        module = str(self.module)

        enabled_at = self.enabled_at.isoformat()

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization": organization,
                "module": module,
                "enabled_at": enabled_at,
            }
        )
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        organization = UUID(d.pop("organization"))

        module = UUID(d.pop("module"))

        enabled_at = datetime.datetime.fromisoformat(d.pop("enabled_at"))

        enabled = d.pop("enabled", UNSET)

        organization_module = cls(
            id=id,
            organization=organization,
            module=module,
            enabled_at=enabled_at,
            enabled=enabled,
        )

        organization_module.additional_properties = d
        return organization_module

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
