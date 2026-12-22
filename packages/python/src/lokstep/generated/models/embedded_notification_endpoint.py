from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.channel_type_enum import ChannelTypeEnum, check_channel_type_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="EmbeddedNotificationEndpoint")


@_attrs_define
class EmbeddedNotificationEndpoint:
    """
    Attributes:
        id (UUID):
        channel_type (ChannelTypeEnum): * `slack` - Slack
            * `discord` - Discord
        channel_id (str | Unset):
        enabled (bool | Unset):
    """

    id: UUID
    channel_type: ChannelTypeEnum
    channel_id: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        channel_type: str = self.channel_type

        channel_id = self.channel_id

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel_type": channel_type,
            }
        )
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        channel_type = check_channel_type_enum(d.pop("channel_type"))

        channel_id = d.pop("channel_id", UNSET)

        enabled = d.pop("enabled", UNSET)

        embedded_notification_endpoint = cls(
            id=id,
            channel_type=channel_type,
            channel_id=channel_id,
            enabled=enabled,
        )

        embedded_notification_endpoint.additional_properties = d
        return embedded_notification_endpoint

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
