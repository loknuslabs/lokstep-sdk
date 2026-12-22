from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PromotionInputs")


@_attrs_define
class PromotionInputs:
    """
    Attributes:
        tag (str):
        channel (str):
        promoted_from (UUID):
    """

    tag: str
    channel: str
    promoted_from: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tag = self.tag

        channel = self.channel

        promoted_from = str(self.promoted_from)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tag": tag,
                "channel": channel,
                "promoted_from": promoted_from,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tag = d.pop("tag")

        channel = d.pop("channel")

        promoted_from = UUID(d.pop("promoted_from"))

        promotion_inputs = cls(
            tag=tag,
            channel=channel,
            promoted_from=promoted_from,
        )

        promotion_inputs.additional_properties = d
        return promotion_inputs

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
