from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="NotificationSetting")


@_attrs_define
class NotificationSetting:
    """
    Attributes:
        key (str):
        type_ (str):
        description (str):
        value (Any): Effective value after host limits.
        admin_value (Any): Value saved for this application, if any.
        editable (bool):
        locked (bool):
    """

    key: str
    type_: str
    description: str
    value: Any
    admin_value: Any
    editable: bool
    locked: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        type_ = self.type_

        description = self.description

        value = self.value

        admin_value = self.admin_value

        editable = self.editable

        locked = self.locked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "type": type_,
                "description": description,
                "value": value,
                "admin_value": admin_value,
                "editable": editable,
                "locked": locked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        type_ = d.pop("type")

        description = d.pop("description")

        value = d.pop("value")

        admin_value = d.pop("admin_value")

        editable = d.pop("editable")

        locked = d.pop("locked")

        notification_setting = cls(
            key=key,
            type_=type_,
            description=description,
            value=value,
            admin_value=admin_value,
            editable=editable,
            locked=locked,
        )

        notification_setting.additional_properties = d
        return notification_setting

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
