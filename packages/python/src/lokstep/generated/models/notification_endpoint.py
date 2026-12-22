from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.channel_type_enum import ChannelTypeEnum, check_channel_type_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="NotificationEndpoint")


@_attrs_define
class NotificationEndpoint:
    """
    Attributes:
        id (UUID):
        channel_type (ChannelTypeEnum): * `slack` - Slack
            * `discord` - Discord
        created_at (datetime.datetime):
        feedback_item (Any | Unset): The id of the related record, or an object describing it when the caller may see
            it.
        support_ticket (Any | Unset): The id of the related record, or an object describing it when the caller may see
            it.
        feature_request (Any | Unset): The id of the related record, or an object describing it when the caller may see
            it.
        webhook_url (str | Unset):
        channel_id (str | Unset):
        enabled (bool | Unset):
    """

    id: UUID
    channel_type: ChannelTypeEnum
    created_at: datetime.datetime
    feedback_item: Any | Unset = UNSET
    support_ticket: Any | Unset = UNSET
    feature_request: Any | Unset = UNSET
    webhook_url: str | Unset = UNSET
    channel_id: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        channel_type: str = self.channel_type

        created_at = self.created_at.isoformat()

        feedback_item = self.feedback_item

        support_ticket = self.support_ticket

        feature_request = self.feature_request

        webhook_url = self.webhook_url

        channel_id = self.channel_id

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel_type": channel_type,
                "created_at": created_at,
            }
        )
        if feedback_item is not UNSET:
            field_dict["feedback_item"] = feedback_item
        if support_ticket is not UNSET:
            field_dict["support_ticket"] = support_ticket
        if feature_request is not UNSET:
            field_dict["feature_request"] = feature_request
        if webhook_url is not UNSET:
            field_dict["webhook_url"] = webhook_url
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

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        feedback_item = d.pop("feedback_item", UNSET)

        support_ticket = d.pop("support_ticket", UNSET)

        feature_request = d.pop("feature_request", UNSET)

        webhook_url = d.pop("webhook_url", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        enabled = d.pop("enabled", UNSET)

        notification_endpoint = cls(
            id=id,
            channel_type=channel_type,
            created_at=created_at,
            feedback_item=feedback_item,
            support_ticket=support_ticket,
            feature_request=feature_request,
            webhook_url=webhook_url,
            channel_id=channel_id,
            enabled=enabled,
        )

        notification_endpoint.additional_properties = d
        return notification_endpoint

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
