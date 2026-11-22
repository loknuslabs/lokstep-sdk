from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.filter_type_enum import check_filter_type_enum
from ..models.filter_type_enum import FilterTypeEnum
from typing import cast


T = TypeVar("T", bound="ListFilterItemRequest")


@_attrs_define
class ListFilterItemRequest:
    """
    Attributes:
        value (Any):
        filter_type (FilterTypeEnum): * `starts_with` - starts_with
            * `includes` - includes
            * `ends_with` - ends_with
            * `equals` - equals
            * `greater_than` - greater_than
            * `greater_than_or_equal_to` - greater_than_or_equal_to
            * `less_than` - less_than
            * `less_than_or_equal_to` - less_than_or_equal_to
        properties (list[str]):
    """

    value: Any
    filter_type: FilterTypeEnum
    properties: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        filter_type: str = self.filter_type

        properties = self.properties

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "value": value,
                "filter_type": filter_type,
                "properties": properties,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        filter_type = check_filter_type_enum(d.pop("filter_type"))

        properties = cast(list[str], d.pop("properties"))

        list_filter_item_request = cls(
            value=value,
            filter_type=filter_type,
            properties=properties,
        )

        list_filter_item_request.additional_properties = d
        return list_filter_item_request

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
