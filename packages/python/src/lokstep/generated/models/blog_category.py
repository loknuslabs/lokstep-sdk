from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BlogCategory")


@_attrs_define
class BlogCategory:
    """
    Attributes:
        id (UUID):
        app (UUID):
        name (str):
        entries (int): How many entries use it. Default: 0.
        sort_order (int | Unset):
    """

    id: UUID
    app: UUID
    name: str
    entries: int = 0
    sort_order: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        name = self.name

        entries = self.entries

        sort_order = self.sort_order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "name": name,
                "entries": entries,
            }
        )
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        name = d.pop("name")

        entries = d.pop("entries")

        sort_order = d.pop("sort_order", UNSET)

        blog_category = cls(
            id=id,
            app=app,
            name=name,
            entries=entries,
            sort_order=sort_order,
        )

        blog_category.additional_properties = d
        return blog_category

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
