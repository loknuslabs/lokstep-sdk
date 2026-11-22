from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.key_enum import check_key_enum
from ..models.key_enum import KeyEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="Module")


@_attrs_define
class Module:
    """
    Attributes:
        id (UUID):
        key (KeyEnum): * `licensing` - Licensing
            * `builds` - Build Tracking
            * `billing` - Billing
            * `feedback` - Feedback
            * `beta` - Beta Programs
            * `automation` - Automations
        display_name (str):
        created_at (datetime.datetime):
        description (str | Unset):
        is_active (bool | Unset):
    """

    id: UUID
    key: KeyEnum
    display_name: str
    created_at: datetime.datetime
    description: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        key: str = self.key

        display_name = self.display_name

        created_at = self.created_at.isoformat()

        description = self.description

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "key": key,
                "display_name": display_name,
                "created_at": created_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        key = check_key_enum(d.pop("key"))

        display_name = d.pop("display_name")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        description = d.pop("description", UNSET)

        is_active = d.pop("is_active", UNSET)

        module = cls(
            id=id,
            key=key,
            display_name=display_name,
            created_at=created_at,
            description=description,
            is_active=is_active,
        )

        module.additional_properties = d
        return module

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
