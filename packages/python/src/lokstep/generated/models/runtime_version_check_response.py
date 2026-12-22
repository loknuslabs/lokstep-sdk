from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.runtime_latest_build import RuntimeLatestBuild


T = TypeVar("T", bound="RuntimeVersionCheckResponse")


@_attrs_define
class RuntimeVersionCheckResponse:
    """
    Attributes:
        update_available (bool):
        latest (None | RuntimeLatestBuild):
    """

    update_available: bool
    latest: None | RuntimeLatestBuild
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.runtime_latest_build import RuntimeLatestBuild  # noqa: PLC0415

        update_available = self.update_available

        latest: dict[str, Any] | None
        if isinstance(self.latest, RuntimeLatestBuild):
            latest = self.latest.to_dict()
        else:
            latest = self.latest

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "update_available": update_available,
                "latest": latest,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_latest_build import RuntimeLatestBuild  # noqa: PLC0415

        d = dict(src_dict)
        update_available = d.pop("update_available")

        def _parse_latest(data: object) -> None | RuntimeLatestBuild:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                latest_type_1 = RuntimeLatestBuild.from_dict(data)

                return latest_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RuntimeLatestBuild, data)

        latest = _parse_latest(d.pop("latest"))

        runtime_version_check_response = cls(
            update_available=update_available,
            latest=latest,
        )

        runtime_version_check_response.additional_properties = d
        return runtime_version_check_response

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
