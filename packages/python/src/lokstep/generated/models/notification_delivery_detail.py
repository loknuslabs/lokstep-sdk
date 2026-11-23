from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
    from ..models.notification_delivery_detail_context import NotificationDeliveryDetailContext
    from ..models.notification_delivery_detail_payload import NotificationDeliveryDetailPayload


T = TypeVar("T", bound="NotificationDeliveryDetail")


@_attrs_define
class NotificationDeliveryDetail:
    """
    Attributes:
        id (int):
        rule (int | None):
        channel (int | None):
        provider (str):
        event_type (str):
        status (str):
        skip_reason (str):
        is_test (bool):
        attempts (int):
        response_status (int | None):
        error (str):
        scheduled_for (datetime.datetime | None):
        created_at (datetime.datetime):
        sent_at (datetime.datetime | None):
        payload (NotificationDeliveryDetailPayload):
        context (NotificationDeliveryDetailContext):
    """

    id: int
    rule: int | None
    channel: int | None
    provider: str
    event_type: str
    status: str
    skip_reason: str
    is_test: bool
    attempts: int
    response_status: int | None
    error: str
    scheduled_for: datetime.datetime | None
    created_at: datetime.datetime
    sent_at: datetime.datetime | None
    payload: NotificationDeliveryDetailPayload
    context: NotificationDeliveryDetailContext
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_delivery_detail_context import NotificationDeliveryDetailContext  # noqa: PLC0415
        from ..models.notification_delivery_detail_payload import NotificationDeliveryDetailPayload  # noqa: PLC0415

        id = self.id

        rule: int | None
        rule = self.rule

        channel: int | None
        channel = self.channel

        provider = self.provider

        event_type = self.event_type

        status = self.status

        skip_reason = self.skip_reason

        is_test = self.is_test

        attempts = self.attempts

        response_status: int | None
        response_status = self.response_status

        error = self.error

        scheduled_for: None | str
        if isinstance(self.scheduled_for, datetime.datetime):
            scheduled_for = self.scheduled_for.isoformat()
        else:
            scheduled_for = self.scheduled_for

        created_at = self.created_at.isoformat()

        sent_at: None | str
        if isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        payload = self.payload.to_dict()

        context = self.context.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "rule": rule,
                "channel": channel,
                "provider": provider,
                "event_type": event_type,
                "status": status,
                "skip_reason": skip_reason,
                "is_test": is_test,
                "attempts": attempts,
                "response_status": response_status,
                "error": error,
                "scheduled_for": scheduled_for,
                "created_at": created_at,
                "sent_at": sent_at,
                "payload": payload,
                "context": context,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_delivery_detail_context import NotificationDeliveryDetailContext  # noqa: PLC0415
        from ..models.notification_delivery_detail_payload import NotificationDeliveryDetailPayload  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_rule(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        rule = _parse_rule(d.pop("rule"))

        def _parse_channel(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        channel = _parse_channel(d.pop("channel"))

        provider = d.pop("provider")

        event_type = d.pop("event_type")

        status = d.pop("status")

        skip_reason = d.pop("skip_reason")

        is_test = d.pop("is_test")

        attempts = d.pop("attempts")

        def _parse_response_status(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        response_status = _parse_response_status(d.pop("response_status"))

        error = d.pop("error")

        def _parse_scheduled_for(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_for_type_0 = datetime.datetime.fromisoformat(data)

                return scheduled_for_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        scheduled_for = _parse_scheduled_for(d.pop("scheduled_for"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_sent_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        sent_at = _parse_sent_at(d.pop("sent_at"))

        payload = NotificationDeliveryDetailPayload.from_dict(d.pop("payload"))

        context = NotificationDeliveryDetailContext.from_dict(d.pop("context"))

        notification_delivery_detail = cls(
            id=id,
            rule=rule,
            channel=channel,
            provider=provider,
            event_type=event_type,
            status=status,
            skip_reason=skip_reason,
            is_test=is_test,
            attempts=attempts,
            response_status=response_status,
            error=error,
            scheduled_for=scheduled_for,
            created_at=created_at,
            sent_at=sent_at,
            payload=payload,
            context=context,
        )

        notification_delivery_detail.additional_properties = d
        return notification_delivery_detail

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
