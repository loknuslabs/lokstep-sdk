from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ResolveGroups")


@_attrs_define
class ResolveGroups:
    """
    Attributes:
        frozen (list[str]):
        ci (list[str]):
        live (list[str]):
    """

    frozen: list[str]
    ci: list[str]
    live: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        frozen = self.frozen

        ci = self.ci

        live = self.live

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "frozen": frozen,
                "ci": ci,
                "live": live,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        frozen = cast(list[str], d.pop("frozen"))

        ci = cast(list[str], d.pop("ci"))

        live = cast(list[str], d.pop("live"))

        resolve_groups = cls(
            frozen=frozen,
            ci=ci,
            live=live,
        )

        resolve_groups.additional_properties = d
        return resolve_groups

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
