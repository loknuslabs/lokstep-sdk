from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.notification_provider_capabilities import NotificationProviderCapabilities
    from ..models.notification_provider_field import NotificationProviderField


T = TypeVar("T", bound="NotificationProvider")


@_attrs_define
class NotificationProvider:
    """
    Attributes:
        key (str):
        label (str):
        description (str):
        enabled (bool):
        ready (bool):
        channel_fields (list[NotificationProviderField]):
        message_fields (list[NotificationProviderField]):
        capabilities (NotificationProviderCapabilities):
        problems (list[str] | Unset):
    """

    key: str
    label: str
    description: str
    enabled: bool
    ready: bool
    channel_fields: list[NotificationProviderField]
    message_fields: list[NotificationProviderField]
    capabilities: NotificationProviderCapabilities
    problems: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_provider_capabilities import NotificationProviderCapabilities  # noqa: PLC0415
        from ..models.notification_provider_field import NotificationProviderField  # noqa: PLC0415

        key = self.key

        label = self.label

        description = self.description

        enabled = self.enabled

        ready = self.ready

        channel_fields = []
        for channel_fields_item_data in self.channel_fields:
            channel_fields_item = channel_fields_item_data.to_dict()
            channel_fields.append(channel_fields_item)

        message_fields = []
        for message_fields_item_data in self.message_fields:
            message_fields_item = message_fields_item_data.to_dict()
            message_fields.append(message_fields_item)

        capabilities = self.capabilities.to_dict()

        problems: list[str] | Unset = UNSET
        if not isinstance(self.problems, Unset):
            problems = self.problems

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "label": label,
                "description": description,
                "enabled": enabled,
                "ready": ready,
                "channel_fields": channel_fields,
                "message_fields": message_fields,
                "capabilities": capabilities,
            }
        )
        if problems is not UNSET:
            field_dict["problems"] = problems

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_provider_capabilities import NotificationProviderCapabilities  # noqa: PLC0415
        from ..models.notification_provider_field import NotificationProviderField  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        label = d.pop("label")

        description = d.pop("description")

        enabled = d.pop("enabled")

        ready = d.pop("ready")

        channel_fields = []
        _channel_fields = d.pop("channel_fields")
        for channel_fields_item_data in _channel_fields:
            channel_fields_item = NotificationProviderField.from_dict(channel_fields_item_data)

            channel_fields.append(channel_fields_item)

        message_fields = []
        _message_fields = d.pop("message_fields")
        for message_fields_item_data in _message_fields:
            message_fields_item = NotificationProviderField.from_dict(message_fields_item_data)

            message_fields.append(message_fields_item)

        capabilities = NotificationProviderCapabilities.from_dict(d.pop("capabilities"))

        problems = cast(list[str], d.pop("problems", UNSET))

        notification_provider = cls(
            key=key,
            label=label,
            description=description,
            enabled=enabled,
            ready=ready,
            channel_fields=channel_fields,
            message_fields=message_fields,
            capabilities=capabilities,
            problems=problems,
        )

        notification_provider.additional_properties = d
        return notification_provider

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
