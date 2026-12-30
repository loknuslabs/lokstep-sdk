from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PublicPlatform")


@_attrs_define
class PublicPlatform:
    """
    Attributes:
        name (str): The product name to show people.
        operator_name (str):
        operator_url (str):
    """

    name: str
    operator_name: str
    operator_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        operator_name = self.operator_name

        operator_url = self.operator_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "operator_name": operator_name,
                "operator_url": operator_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        operator_name = d.pop("operator_name")

        operator_url = d.pop("operator_url")

        public_platform = cls(
            name=name,
            operator_name=operator_name,
            operator_url=operator_url,
        )

        public_platform.additional_properties = d
        return public_platform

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
