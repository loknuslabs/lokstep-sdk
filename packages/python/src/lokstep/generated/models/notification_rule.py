from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.message_mode_enum import check_message_mode_enum
from ..models.message_mode_enum import MessageModeEnum
from typing import cast
import datetime

if TYPE_CHECKING:
    from ..models.notification_rule_filters_item import NotificationRuleFiltersItem
    from ..models.notification_rule_message import NotificationRuleMessage
    from ..models.notification_rule_schedule import NotificationRuleSchedule


T = TypeVar("T", bound="NotificationRule")


@_attrs_define
class NotificationRule:
    """
    Attributes:
        id (int):
        channel (int):
        event_type (str):
        enabled (bool):
        filters (list[NotificationRuleFiltersItem]):
        schedule (NotificationRuleSchedule):
        cooldown_seconds (int):
        max_per_hour (int):
        message_mode (MessageModeEnum): * `inherit` - inherit
            * `template` - template
            * `raw` - raw
        message (NotificationRuleMessage):
        created_at (datetime.datetime):
    """

    id: int
    channel: int
    event_type: str
    enabled: bool
    filters: list[NotificationRuleFiltersItem]
    schedule: NotificationRuleSchedule
    cooldown_seconds: int
    max_per_hour: int
    message_mode: MessageModeEnum
    message: NotificationRuleMessage
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_rule_filters_item import NotificationRuleFiltersItem  # noqa: PLC0415
        from ..models.notification_rule_message import NotificationRuleMessage  # noqa: PLC0415
        from ..models.notification_rule_schedule import NotificationRuleSchedule  # noqa: PLC0415

        id = self.id

        channel = self.channel

        event_type = self.event_type

        enabled = self.enabled

        filters = []
        for filters_item_data in self.filters:
            filters_item = filters_item_data.to_dict()
            filters.append(filters_item)

        schedule = self.schedule.to_dict()

        cooldown_seconds = self.cooldown_seconds

        max_per_hour = self.max_per_hour

        message_mode: str = self.message_mode

        message = self.message.to_dict()

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel": channel,
                "event_type": event_type,
                "enabled": enabled,
                "filters": filters,
                "schedule": schedule,
                "cooldown_seconds": cooldown_seconds,
                "max_per_hour": max_per_hour,
                "message_mode": message_mode,
                "message": message,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_rule_filters_item import NotificationRuleFiltersItem  # noqa: PLC0415
        from ..models.notification_rule_message import NotificationRuleMessage  # noqa: PLC0415
        from ..models.notification_rule_schedule import NotificationRuleSchedule  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        channel = d.pop("channel")

        event_type = d.pop("event_type")

        enabled = d.pop("enabled")

        filters = []
        _filters = d.pop("filters")
        for filters_item_data in _filters:
            filters_item = NotificationRuleFiltersItem.from_dict(filters_item_data)

            filters.append(filters_item)

        schedule = NotificationRuleSchedule.from_dict(d.pop("schedule"))

        cooldown_seconds = d.pop("cooldown_seconds")

        max_per_hour = d.pop("max_per_hour")

        message_mode = check_message_mode_enum(d.pop("message_mode"))

        message = NotificationRuleMessage.from_dict(d.pop("message"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        notification_rule = cls(
            id=id,
            channel=channel,
            event_type=event_type,
            enabled=enabled,
            filters=filters,
            schedule=schedule,
            cooldown_seconds=cooldown_seconds,
            max_per_hour=max_per_hour,
            message_mode=message_mode,
            message=message,
            created_at=created_at,
        )

        notification_rule.additional_properties = d
        return notification_rule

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
