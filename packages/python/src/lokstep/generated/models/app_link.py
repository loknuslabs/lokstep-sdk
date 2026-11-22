from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kind_enum import check_kind_enum
from ..models.kind_enum import KindEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID


T = TypeVar("T", bound="AppLink")


@_attrs_define
class AppLink:
    """
    Attributes:
        id (UUID):
        kind (KindEnum): * `github` - GitHub
            * `documentation` - Documentation
            * `package` - Package
            * `download` - Download
            * `other` - Other
        url (str):
        label (str | Unset):  Default: ''.
        sort_order (int | Unset):
    """

    id: UUID
    kind: KindEnum
    url: str
    label: str | Unset = ""
    sort_order: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind: str = self.kind

        url = self.url

        label = self.label

        sort_order = self.sort_order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "url": url,
            }
        )
        if label is not UNSET:
            field_dict["label"] = label
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = check_kind_enum(d.pop("kind"))

        url = d.pop("url")

        label = d.pop("label", UNSET)

        sort_order = d.pop("sort_order", UNSET)

        app_link = cls(
            id=id,
            kind=kind,
            url=url,
            label=label,
            sort_order=sort_order,
        )

        app_link.additional_properties = d
        return app_link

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
