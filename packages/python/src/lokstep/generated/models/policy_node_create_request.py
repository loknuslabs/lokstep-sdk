from __future__ import annotations

import json
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_settings_request import PolicySettingsRequest


T = TypeVar("T", bound="PolicyNodeCreateRequest")


@_attrs_define
class PolicyNodeCreateRequest:
    """
    Attributes:
        channel (str):
        distribution (None | str | Unset):
        version (None | str | Unset):
        settings (PolicySettingsRequest | Unset): Writable settings; every field is optional and null means "inherit".
    """

    channel: str
    distribution: None | str | Unset = UNSET
    version: None | str | Unset = UNSET
    settings: PolicySettingsRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel

        distribution: None | str | Unset
        if isinstance(self.distribution, Unset):
            distribution = UNSET
        else:
            distribution = self.distribution

        version: None | str | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
            }
        )
        if distribution is not UNSET:
            field_dict["distribution"] = distribution
        if version is not UNSET:
            field_dict["version"] = version
        if settings is not UNSET:
            field_dict["settings"] = settings

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("channel", (None, str(self.channel).encode(), "text/plain")))

        if not isinstance(self.distribution, Unset):
            if isinstance(self.distribution, str):
                files.append(
                    ("distribution", (None, str(self.distribution).encode(), "text/plain"))
                )
            else:
                files.append(
                    ("distribution", (None, str(self.distribution).encode(), "text/plain"))
                )

        if not isinstance(self.version, Unset):
            if isinstance(self.version, str):
                files.append(("version", (None, str(self.version).encode(), "text/plain")))
            else:
                files.append(("version", (None, str(self.version).encode(), "text/plain")))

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
        channel = d.pop("channel")

        def _parse_distribution(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        distribution = _parse_distribution(d.pop("distribution", UNSET))

        def _parse_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        _settings = d.pop("settings", UNSET)
        settings: PolicySettingsRequest | Unset
        if isinstance(_settings, Unset):
            settings = UNSET
        else:
            settings = PolicySettingsRequest.from_dict(_settings)

        policy_node_create_request = cls(
            channel=channel,
            distribution=distribution,
            version=version,
            settings=settings,
        )

        policy_node_create_request.additional_properties = d
        return policy_node_create_request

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
