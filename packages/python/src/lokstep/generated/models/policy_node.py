from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.channel_enum import ChannelEnum, check_channel_enum
from ..models.distribution_enum import DistributionEnum, check_distribution_enum

if TYPE_CHECKING:
    from ..models.policy_node_resolved import PolicyNodeResolved
    from ..models.policy_node_settings import PolicyNodeSettings


T = TypeVar("T", bound="PolicyNode")


@_attrs_define
class PolicyNode:
    """
    Attributes:
        id (UUID):
        channel (ChannelEnum | None):
        distribution (DistributionEnum | None):
        version (None | str):
        settings (PolicyNodeSettings):
        resolved (PolicyNodeResolved):
        revision (int):
    """

    id: UUID
    channel: ChannelEnum | None
    distribution: DistributionEnum | None
    version: None | str
    settings: PolicyNodeSettings
    resolved: PolicyNodeResolved
    revision: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        channel: None | str
        if isinstance(self.channel, str):
            channel = self.channel
        else:
            channel = self.channel

        distribution: None | str
        if isinstance(self.distribution, str):
            distribution = self.distribution
        else:
            distribution = self.distribution

        version: None | str
        version = self.version

        settings = self.settings.to_dict()

        resolved = self.resolved.to_dict()

        revision = self.revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel": channel,
                "distribution": distribution,
                "version": version,
                "settings": settings,
                "resolved": resolved,
                "revision": revision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_node_resolved import PolicyNodeResolved  # noqa: PLC0415
        from ..models.policy_node_settings import PolicyNodeSettings  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_channel(data: object) -> ChannelEnum | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_type_0 = check_channel_enum(data)

                return channel_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ChannelEnum | None, data)

        channel = _parse_channel(d.pop("channel"))

        def _parse_distribution(data: object) -> DistributionEnum | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                distribution_type_0 = check_distribution_enum(data)

                return distribution_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DistributionEnum | None, data)

        distribution = _parse_distribution(d.pop("distribution"))

        def _parse_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        version = _parse_version(d.pop("version"))

        settings = PolicyNodeSettings.from_dict(d.pop("settings"))

        resolved = PolicyNodeResolved.from_dict(d.pop("resolved"))

        revision = d.pop("revision")

        policy_node = cls(
            id=id,
            channel=channel,
            distribution=distribution,
            version=version,
            settings=settings,
            resolved=resolved,
            revision=revision,
        )

        policy_node.additional_properties = d
        return policy_node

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
