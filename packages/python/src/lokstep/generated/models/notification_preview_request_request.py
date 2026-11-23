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
    from ..models.notification_preview_request_request_context_type_0 import (
        NotificationPreviewRequestRequestContextType0,
    )
    from ..models.notification_preview_request_request_message import (
        NotificationPreviewRequestRequestMessage,
    )


T = TypeVar("T", bound="NotificationPreviewRequestRequest")


@_attrs_define
class NotificationPreviewRequestRequest:
    """
    Attributes:
        event_type (str):
        channel (int | None | Unset):
        provider (str | Unset):  Default: 'discord'.
        message_mode (MessageModeEnum | Unset): * `inherit` - inherit
            * `template` - template
            * `raw` - raw Default: 'inherit'.
        message (NotificationPreviewRequestRequestMessage | Unset):
        context (None | NotificationPreviewRequestRequestContextType0 | Unset): Context values. Defaults to the event's
            sample context.
    """

    event_type: str
    channel: int | None | Unset = UNSET
    provider: str | Unset = "discord"
    message_mode: MessageModeEnum | Unset = "inherit"
    message: NotificationPreviewRequestRequestMessage | Unset = UNSET
    context: None | NotificationPreviewRequestRequestContextType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_preview_request_request_context_type_0 import (
            NotificationPreviewRequestRequestContextType0,
        )  # noqa: PLC0415
        from ..models.notification_preview_request_request_message import (
            NotificationPreviewRequestRequestMessage,
        )  # noqa: PLC0415

        event_type = self.event_type

        channel: int | None | Unset
        if isinstance(self.channel, Unset):
            channel = UNSET
        else:
            channel = self.channel

        provider = self.provider

        message_mode: str | Unset = UNSET
        if not isinstance(self.message_mode, Unset):
            message_mode = self.message_mode

        message: dict[str, Any] | Unset = UNSET
        if not isinstance(self.message, Unset):
            message = self.message.to_dict()

        context: dict[str, Any] | None | Unset
        if isinstance(self.context, Unset):
            context = UNSET
        elif isinstance(self.context, NotificationPreviewRequestRequestContextType0):
            context = self.context.to_dict()
        else:
            context = self.context

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "event_type": event_type,
            }
        )
        if channel is not UNSET:
            field_dict["channel"] = channel
        if provider is not UNSET:
            field_dict["provider"] = provider
        if message_mode is not UNSET:
            field_dict["message_mode"] = message_mode
        if message is not UNSET:
            field_dict["message"] = message
        if context is not UNSET:
            field_dict["context"] = context

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        from ..models.notification_preview_request_request_context_type_0 import (
            NotificationPreviewRequestRequestContextType0,
        )  # noqa: PLC0415
        from ..models.notification_preview_request_request_message import (
            NotificationPreviewRequestRequestMessage,
        )  # noqa: PLC0415

        files: types.RequestFiles = []

        files.append(("event_type", (None, str(self.event_type).encode(), "text/plain")))

        if not isinstance(self.channel, Unset):
            if isinstance(self.channel, int):
                files.append(("channel", (None, str(self.channel).encode(), "text/plain")))
            else:
                files.append(("channel", (None, str(self.channel).encode(), "text/plain")))

        if not isinstance(self.provider, Unset):
            files.append(("provider", (None, str(self.provider).encode(), "text/plain")))

        if not isinstance(self.message_mode, Unset):
            files.append(("message_mode", (None, str(self.message_mode).encode(), "text/plain")))

        if not isinstance(self.message, Unset):
            files.append(
                ("message", (None, json.dumps(self.message.to_dict()).encode(), "application/json"))
            )

        if not isinstance(self.context, Unset):
            if isinstance(self.context, NotificationPreviewRequestRequestContextType0):
                files.append(
                    (
                        "context",
                        (None, json.dumps(self.context.to_dict()).encode(), "application/json"),
                    )
                )
            else:
                files.append(("context", (None, str(self.context).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_preview_request_request_context_type_0 import (
            NotificationPreviewRequestRequestContextType0,
        )  # noqa: PLC0415
        from ..models.notification_preview_request_request_message import (
            NotificationPreviewRequestRequestMessage,
        )  # noqa: PLC0415

        d = dict(src_dict)
        event_type = d.pop("event_type")

        def _parse_channel(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        channel = _parse_channel(d.pop("channel", UNSET))

        provider = d.pop("provider", UNSET)

        _message_mode = d.pop("message_mode", UNSET)
        message_mode: MessageModeEnum | Unset
        if isinstance(_message_mode, Unset):
            message_mode = UNSET
        else:
            message_mode = check_message_mode_enum(_message_mode)

        _message = d.pop("message", UNSET)
        message: NotificationPreviewRequestRequestMessage | Unset
        if isinstance(_message, Unset):
            message = UNSET
        else:
            message = NotificationPreviewRequestRequestMessage.from_dict(_message)

        def _parse_context(
            data: object,
        ) -> None | NotificationPreviewRequestRequestContextType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                context_type_0 = NotificationPreviewRequestRequestContextType0.from_dict(data)

                return context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotificationPreviewRequestRequestContextType0 | Unset, data)

        context = _parse_context(d.pop("context", UNSET))

        notification_preview_request_request = cls(
            event_type=event_type,
            channel=channel,
            provider=provider,
            message_mode=message_mode,
            message=message,
            context=context,
        )

        notification_preview_request_request.additional_properties = d
        return notification_preview_request_request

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
