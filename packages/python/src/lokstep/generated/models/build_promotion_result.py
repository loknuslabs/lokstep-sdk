from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.build import Build


T = TypeVar("T", bound="BuildPromotionResult")


@_attrs_define
class BuildPromotionResult:
    """Serializer for individual build promotion result

    Attributes:
        original_build (Build):
        promoted_build (Build):
        from_track (str):
        to_track (str):
    """

    original_build: Build
    promoted_build: Build
    from_track: str
    to_track: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.build import Build  # noqa: PLC0415

        original_build = self.original_build.to_dict()

        promoted_build = self.promoted_build.to_dict()

        from_track = self.from_track

        to_track = self.to_track

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "original_build": original_build,
                "promoted_build": promoted_build,
                "from_track": from_track,
                "to_track": to_track,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.build import Build  # noqa: PLC0415

        d = dict(src_dict)
        original_build = Build.from_dict(d.pop("original_build"))

        promoted_build = Build.from_dict(d.pop("promoted_build"))

        from_track = d.pop("from_track")

        to_track = d.pop("to_track")

        build_promotion_result = cls(
            original_build=original_build,
            promoted_build=promoted_build,
            from_track=from_track,
            to_track=to_track,
        )

        build_promotion_result.additional_properties = d
        return build_promotion_result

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
