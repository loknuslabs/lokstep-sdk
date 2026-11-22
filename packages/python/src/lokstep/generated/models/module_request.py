from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.key_enum import check_key_enum
from ..models.key_enum import KeyEnum
from ..types import UNSET, Unset
from typing import cast


T = TypeVar("T", bound="ModuleRequest")


@_attrs_define
class ModuleRequest:
    """
    Attributes:
        key (KeyEnum): * `licensing` - Licensing
            * `builds` - Build Tracking
            * `billing` - Billing
            * `feedback` - Feedback
            * `beta` - Beta Programs
            * `automation` - Automations
        display_name (str):
        description (str | Unset):
        is_active (bool | Unset):
    """

    key: KeyEnum
    display_name: str
    description: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key: str = self.key

        display_name = self.display_name

        description = self.description

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "display_name": display_name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("key", (None, str(self.key).encode(), "text/plain")))

        files.append(("display_name", (None, str(self.display_name).encode(), "text/plain")))

        if not isinstance(self.description, Unset):
            files.append(("description", (None, str(self.description).encode(), "text/plain")))

        if not isinstance(self.is_active, Unset):
            files.append(("is_active", (None, str(self.is_active).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = check_key_enum(d.pop("key"))

        display_name = d.pop("display_name")

        description = d.pop("description", UNSET)

        is_active = d.pop("is_active", UNSET)

        module_request = cls(
            key=key,
            display_name=display_name,
            description=description,
            is_active=is_active,
        )

        module_request.additional_properties = d
        return module_request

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
