from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.build import Build
    from ..models.compatibility_obj import CompatibilityObj


T = TypeVar("T", bound="BuildVersionCompatibilityResponse")


@_attrs_define
class BuildVersionCompatibilityResponse:
    """
    Attributes:
        builds (list[Build]):
        compatible_builds (list[CompatibilityObj]):
    """

    builds: list[Build]
    compatible_builds: list[CompatibilityObj]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.build import Build  # noqa: PLC0415
        from ..models.compatibility_obj import CompatibilityObj  # noqa: PLC0415

        builds = []
        for builds_item_data in self.builds:
            builds_item = builds_item_data.to_dict()
            builds.append(builds_item)

        compatible_builds = []
        for compatible_builds_item_data in self.compatible_builds:
            compatible_builds_item = compatible_builds_item_data.to_dict()
            compatible_builds.append(compatible_builds_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "builds": builds,
                "compatible_builds": compatible_builds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.build import Build  # noqa: PLC0415
        from ..models.compatibility_obj import CompatibilityObj  # noqa: PLC0415

        d = dict(src_dict)
        builds = []
        _builds = d.pop("builds")
        for builds_item_data in _builds:
            builds_item = Build.from_dict(builds_item_data)

            builds.append(builds_item)

        compatible_builds = []
        _compatible_builds = d.pop("compatible_builds")
        for compatible_builds_item_data in _compatible_builds:
            compatible_builds_item = CompatibilityObj.from_dict(compatible_builds_item_data)

            compatible_builds.append(compatible_builds_item)

        build_version_compatibility_response = cls(
            builds=builds,
            compatible_builds=compatible_builds,
        )

        build_version_compatibility_response.additional_properties = d
        return build_version_compatibility_response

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
