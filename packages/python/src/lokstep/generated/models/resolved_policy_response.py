from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.resolve_contributing import ResolveContributing
    from ..models.resolve_groups import ResolveGroups
    from ..models.resolved_policy_response_settings import ResolvedPolicyResponseSettings


T = TypeVar("T", bound="ResolvedPolicyResponse")


@_attrs_define
class ResolvedPolicyResponse:
    """
    Attributes:
        settings (ResolvedPolicyResponseSettings):
        contributing (list[ResolveContributing]):
        groups (ResolveGroups):
    """

    settings: ResolvedPolicyResponseSettings
    contributing: list[ResolveContributing]
    groups: ResolveGroups
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        settings = self.settings.to_dict()

        contributing = []
        for contributing_item_data in self.contributing:
            contributing_item = contributing_item_data.to_dict()
            contributing.append(contributing_item)

        groups = self.groups.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "settings": settings,
                "contributing": contributing,
                "groups": groups,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resolve_contributing import ResolveContributing  # noqa: PLC0415
        from ..models.resolve_groups import ResolveGroups  # noqa: PLC0415
        from ..models.resolved_policy_response_settings import ResolvedPolicyResponseSettings  # noqa: PLC0415

        d = dict(src_dict)
        settings = ResolvedPolicyResponseSettings.from_dict(d.pop("settings"))

        contributing = []
        _contributing = d.pop("contributing")
        for contributing_item_data in _contributing:
            contributing_item = ResolveContributing.from_dict(contributing_item_data)

            contributing.append(contributing_item)

        groups = ResolveGroups.from_dict(d.pop("groups"))

        resolved_policy_response = cls(
            settings=settings,
            contributing=contributing,
            groups=groups,
        )

        resolved_policy_response.additional_properties = d
        return resolved_policy_response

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
