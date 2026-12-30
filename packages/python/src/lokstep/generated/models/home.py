from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.home_app import HomeApp
    from ..models.home_attention import HomeAttention


T = TypeVar("T", bound="Home")


@_attrs_define
class Home:
    """
    Attributes:
        attention (list[HomeAttention]):
        apps_total (int): `apps` holds the 50 that changed last.
        apps (list[HomeApp]):
    """

    attention: list[HomeAttention]
    apps_total: int
    apps: list[HomeApp]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attention = []
        for attention_item_data in self.attention:
            attention_item = attention_item_data.to_dict()
            attention.append(attention_item)

        apps_total = self.apps_total

        apps = []
        for apps_item_data in self.apps:
            apps_item = apps_item_data.to_dict()
            apps.append(apps_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attention": attention,
                "apps_total": apps_total,
                "apps": apps,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.home_app import HomeApp  # noqa: PLC0415
        from ..models.home_attention import HomeAttention  # noqa: PLC0415

        d = dict(src_dict)
        attention = []
        _attention = d.pop("attention")
        for attention_item_data in _attention:
            attention_item = HomeAttention.from_dict(attention_item_data)

            attention.append(attention_item)

        apps_total = d.pop("apps_total")

        apps = []
        _apps = d.pop("apps")
        for apps_item_data in _apps:
            apps_item = HomeApp.from_dict(apps_item_data)

            apps.append(apps_item)

        home = cls(
            attention=attention,
            apps_total=apps_total,
            apps=apps,
        )

        home.additional_properties = d
        return home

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
