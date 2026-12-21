from __future__ import annotations

import json
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_settings_request import PolicySettingsRequest


T = TypeVar("T", bound="PatchedPolicyNodeUpdateRequest")


@_attrs_define
class PatchedPolicyNodeUpdateRequest:
    """
    Attributes:
        settings (PolicySettingsRequest | Unset): Writable settings; every field is optional and null means "inherit".
    """

    settings: PolicySettingsRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if settings is not UNSET:
            field_dict["settings"] = settings

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.settings, Unset):
            files.append(
                (
                    "settings",
                    (None, json.dumps(self.settings.to_dict()).encode(), "application/json"),
                )
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_settings_request import PolicySettingsRequest  # noqa: PLC0415

        d = dict(src_dict)
        _settings = d.pop("settings", UNSET)
        settings: PolicySettingsRequest | Unset
        if isinstance(_settings, Unset):
            settings = UNSET
        else:
            settings = PolicySettingsRequest.from_dict(_settings)

        patched_policy_node_update_request = cls(
            settings=settings,
        )

        patched_policy_node_update_request.additional_properties = d
        return patched_policy_node_update_request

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
