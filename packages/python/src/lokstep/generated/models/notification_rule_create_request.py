from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.message_mode_enum import check_message_mode_enum
from ..models.message_mode_enum import MessageModeEnum
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.notification_rule_create_request_filters_item import (
        NotificationRuleCreateRequestFiltersItem,
    )
    from ..models.notification_rule_create_request_message import (
        NotificationRuleCreateRequestMessage,
    )
    from ..models.notification_rule_create_request_schedule import (
        NotificationRuleCreateRequestSchedule,
    )


T = TypeVar("T", bound="NotificationRuleCreateRequest")


@_attrs_define
class NotificationRuleCreateRequest:
    """
    Attributes:
        channel (int):
        event_type (str):
        enabled (bool | Unset):
        filters (list[NotificationRuleCreateRequestFiltersItem] | Unset): List of {field, op, value}. op is one of eq,
            neq, in, contains, gte, lte. All must match.
        schedule (NotificationRuleCreateRequestSchedule | Unset): Active window: {days: [0-6, Monday=0], start: 'HH:MM',
            end: 'HH:MM', timezone, behavior: skip|defer}.
        cooldown_seconds (int | Unset):
        max_per_hour (int | Unset): 0 means unlimited.
        message_mode (MessageModeEnum | Unset): * `inherit` - inherit
            * `template` - template
            * `raw` - raw
        message (NotificationRuleCreateRequestMessage | Unset):
    """

    channel: int
    event_type: str
    enabled: bool | Unset = UNSET
    filters: list[NotificationRuleCreateRequestFiltersItem] | Unset = UNSET
    schedule: NotificationRuleCreateRequestSchedule | Unset = UNSET
    cooldown_seconds: int | Unset = UNSET
    max_per_hour: int | Unset = UNSET
    message_mode: MessageModeEnum | Unset = UNSET
    message: NotificationRuleCreateRequestMessage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_rule_create_request_filters_item import (
            NotificationRuleCreateRequestFiltersItem,
        )  # noqa: PLC0415
        from ..models.notification_rule_create_request_message import (
            NotificationRuleCreateRequestMessage,
        )  # noqa: PLC0415
        from ..models.notification_rule_create_request_schedule import (
            NotificationRuleCreateRequestSchedule,
        )  # noqa: PLC0415

        channel = self.channel

        event_type = self.event_type

        enabled = self.enabled

        filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = []
            for filters_item_data in self.filters:
                filters_item = filters_item_data.to_dict()
                filters.append(filters_item)

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        cooldown_seconds = self.cooldown_seconds

        max_per_hour = self.max_per_hour

        message_mode: str | Unset = UNSET
        if not isinstance(self.message_mode, Unset):
            message_mode = self.message_mode

        message: dict[str, Any] | Unset = UNSET
        if not isinstance(self.message, Unset):
            message = self.message.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "event_type": event_type,
            }
        )
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if filters is not UNSET:
            field_dict["filters"] = filters
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if cooldown_seconds is not UNSET:
            field_dict["cooldown_seconds"] = cooldown_seconds
        if max_per_hour is not UNSET:
            field_dict["max_per_hour"] = max_per_hour
        if message_mode is not UNSET:
            field_dict["message_mode"] = message_mode
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        from ..models.notification_rule_create_request_filters_item import (
            NotificationRuleCreateRequestFiltersItem,
        )  # noqa: PLC0415
        from ..models.notification_rule_create_request_message import (
            NotificationRuleCreateRequestMessage,
        )  # noqa: PLC0415
        from ..models.notification_rule_create_request_schedule import (
            NotificationRuleCreateRequestSchedule,
        )  # noqa: PLC0415

        files: types.RequestFiles = []

        files.append(("channel", (None, str(self.channel).encode(), "text/plain")))

        files.append(("event_type", (None, str(self.event_type).encode(), "text/plain")))

        if not isinstance(self.enabled, Unset):
            files.append(("enabled", (None, str(self.enabled).encode(), "text/plain")))

        if not isinstance(self.filters, Unset):
            for filters_item_element in self.filters:
                files.append(
                    (
                        "filters",
                        (
                            None,
                            json.dumps(filters_item_element.to_dict()).encode(),
                            "application/json",
                        ),
                    )
                )

        if not isinstance(self.schedule, Unset):
            files.append(
                (
                    "schedule",
                    (None, json.dumps(self.schedule.to_dict()).encode(), "application/json"),
                )
            )

        if not isinstance(self.cooldown_seconds, Unset):
            files.append(
                ("cooldown_seconds", (None, str(self.cooldown_seconds).encode(), "text/plain"))
            )

        if not isinstance(self.max_per_hour, Unset):
            files.append(("max_per_hour", (None, str(self.max_per_hour).encode(), "text/plain")))

        if not isinstance(self.message_mode, Unset):
            files.append(("message_mode", (None, str(self.message_mode).encode(), "text/plain")))

        if not isinstance(self.message, Unset):
            files.append(
                ("message", (None, json.dumps(self.message.to_dict()).encode(), "application/json"))
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_rule_create_request_filters_item import (
            NotificationRuleCreateRequestFiltersItem,
        )  # noqa: PLC0415
        from ..models.notification_rule_create_request_message import (
            NotificationRuleCreateRequestMessage,
        )  # noqa: PLC0415
        from ..models.notification_rule_create_request_schedule import (
            NotificationRuleCreateRequestSchedule,
        )  # noqa: PLC0415

        d = dict(src_dict)
        channel = d.pop("channel")

        event_type = d.pop("event_type")

        enabled = d.pop("enabled", UNSET)

        _filters = d.pop("filters", UNSET)
        filters: list[NotificationRuleCreateRequestFiltersItem] | Unset = UNSET
        if _filters is not UNSET:
            filters = []
            for filters_item_data in _filters:
                filters_item = NotificationRuleCreateRequestFiltersItem.from_dict(filters_item_data)

                filters.append(filters_item)

        _schedule = d.pop("schedule", UNSET)
        schedule: NotificationRuleCreateRequestSchedule | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = NotificationRuleCreateRequestSchedule.from_dict(_schedule)

        cooldown_seconds = d.pop("cooldown_seconds", UNSET)

        max_per_hour = d.pop("max_per_hour", UNSET)

        _message_mode = d.pop("message_mode", UNSET)
        message_mode: MessageModeEnum | Unset
        if isinstance(_message_mode, Unset):
            message_mode = UNSET
        else:
            message_mode = check_message_mode_enum(_message_mode)

        _message = d.pop("message", UNSET)
        message: NotificationRuleCreateRequestMessage | Unset
        if isinstance(_message, Unset):
            message = UNSET
        else:
            message = NotificationRuleCreateRequestMessage.from_dict(_message)

        notification_rule_create_request = cls(
            channel=channel,
            event_type=event_type,
            enabled=enabled,
            filters=filters,
            schedule=schedule,
            cooldown_seconds=cooldown_seconds,
            max_per_hour=max_per_hour,
            message_mode=message_mode,
            message=message,
        )

        notification_rule_create_request.additional_properties = d
        return notification_rule_create_request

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
