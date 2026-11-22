from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.channel_type_enum import ChannelTypeEnum
from ..models.channel_type_enum import check_channel_type_enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="NotificationEndpoint")


@_attrs_define
class NotificationEndpoint:
    """
    Attributes:
        id (UUID):
        channel_type (ChannelTypeEnum): * `slack` - Slack
            * `discord` - Discord
        created_at (datetime.datetime):
        feedback_item (None | Unset | UUID):
        support_ticket (None | Unset | UUID):
        feature_request (None | Unset | UUID):
        webhook_url (str | Unset):
        channel_id (str | Unset):
        enabled (bool | Unset):
    """

    id: UUID
    channel_type: ChannelTypeEnum
    created_at: datetime.datetime
    feedback_item: None | Unset | UUID = UNSET
    support_ticket: None | Unset | UUID = UNSET
    feature_request: None | Unset | UUID = UNSET
    webhook_url: str | Unset = UNSET
    channel_id: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        channel_type: str = self.channel_type

        created_at = self.created_at.isoformat()

        feedback_item: None | str | Unset
        if isinstance(self.feedback_item, Unset):
            feedback_item = UNSET
        elif isinstance(self.feedback_item, UUID):
            feedback_item = str(self.feedback_item)
        else:
            feedback_item = self.feedback_item

        support_ticket: None | str | Unset
        if isinstance(self.support_ticket, Unset):
            support_ticket = UNSET
        elif isinstance(self.support_ticket, UUID):
            support_ticket = str(self.support_ticket)
        else:
            support_ticket = self.support_ticket

        feature_request: None | str | Unset
        if isinstance(self.feature_request, Unset):
            feature_request = UNSET
        elif isinstance(self.feature_request, UUID):
            feature_request = str(self.feature_request)
        else:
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

        def _parse_feedback_item(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                feedback_item_type_0 = UUID(data)

                return feedback_item_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        feedback_item = _parse_feedback_item(d.pop("feedback_item", UNSET))

        def _parse_support_ticket(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                support_ticket_type_0 = UUID(data)

                return support_ticket_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        support_ticket = _parse_support_ticket(d.pop("support_ticket", UNSET))

        def _parse_feature_request(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                feature_request_type_0 = UUID(data)

                return feature_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        feature_request = _parse_feature_request(d.pop("feature_request", UNSET))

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
