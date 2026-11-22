from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.build_promotion_by_version_response_skipped_item import (
        BuildPromotionByVersionResponseSkippedItem,
    )
    from ..models.build_promotion_result import BuildPromotionResult


T = TypeVar("T", bound="BuildPromotionByVersionResponse")


@_attrs_define
class BuildPromotionByVersionResponse:
    """Serializer for bulk build promotion response

    Attributes:
        version_number (str):
        promoted (list[BuildPromotionResult]):
        skipped (list[BuildPromotionByVersionResponseSkippedItem]):
    """

    version_number: str
    promoted: list[BuildPromotionResult]
    skipped: list[BuildPromotionByVersionResponseSkippedItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.build_promotion_by_version_response_skipped_item import (
            BuildPromotionByVersionResponseSkippedItem,
        )  # noqa: PLC0415
        from ..models.build_promotion_result import BuildPromotionResult  # noqa: PLC0415

        version_number = self.version_number

        promoted = []
        for promoted_item_data in self.promoted:
            promoted_item = promoted_item_data.to_dict()
            promoted.append(promoted_item)

        skipped = []
        for skipped_item_data in self.skipped:
            skipped_item = skipped_item_data.to_dict()
            skipped.append(skipped_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version_number": version_number,
                "promoted": promoted,
                "skipped": skipped,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.build_promotion_by_version_response_skipped_item import (
            BuildPromotionByVersionResponseSkippedItem,
        )  # noqa: PLC0415
        from ..models.build_promotion_result import BuildPromotionResult  # noqa: PLC0415

        d = dict(src_dict)
        version_number = d.pop("version_number")

        promoted = []
        _promoted = d.pop("promoted")
        for promoted_item_data in _promoted:
            promoted_item = BuildPromotionResult.from_dict(promoted_item_data)

            promoted.append(promoted_item)

        skipped = []
        _skipped = d.pop("skipped")
        for skipped_item_data in _skipped:
            skipped_item = BuildPromotionByVersionResponseSkippedItem.from_dict(skipped_item_data)

            skipped.append(skipped_item)

        build_promotion_by_version_response = cls(
            version_number=version_number,
            promoted=promoted,
            skipped=skipped,
        )

        build_promotion_by_version_response.additional_properties = d
        return build_promotion_by_version_response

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
