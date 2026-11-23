from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.notification_event_context_field import NotificationEventContextField
    from ..models.notification_event_default_templates import NotificationEventDefaultTemplates
    from ..models.notification_event_sample_context import NotificationEventSampleContext


T = TypeVar("T", bound="NotificationEvent")


@_attrs_define
class NotificationEvent:
    """
    Attributes:
        key (str):
        label (str):
        description (str):
        category (str):
        enabled (bool):
        context (list[NotificationEventContextField]):
        filterable (list[str]):
        sample_context (NotificationEventSampleContext):
        default_templates (NotificationEventDefaultTemplates): Default message per provider key (for Discord:
            embed_title, embed_description, embed_fields, ...).
        message_editable (bool):
    """

    key: str
    label: str
    description: str
    category: str
    enabled: bool
    context: list[NotificationEventContextField]
    filterable: list[str]
    sample_context: NotificationEventSampleContext
    default_templates: NotificationEventDefaultTemplates
    message_editable: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_event_context_field import NotificationEventContextField  # noqa: PLC0415
        from ..models.notification_event_default_templates import NotificationEventDefaultTemplates  # noqa: PLC0415
        from ..models.notification_event_sample_context import NotificationEventSampleContext  # noqa: PLC0415

        key = self.key

        label = self.label

        description = self.description

        category = self.category

        enabled = self.enabled

        context = []
        for context_item_data in self.context:
            context_item = context_item_data.to_dict()
            context.append(context_item)

        filterable = self.filterable

        sample_context = self.sample_context.to_dict()

        default_templates = self.default_templates.to_dict()

        message_editable = self.message_editable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "label": label,
                "description": description,
                "category": category,
                "enabled": enabled,
                "context": context,
                "filterable": filterable,
                "sample_context": sample_context,
                "default_templates": default_templates,
                "message_editable": message_editable,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_event_context_field import NotificationEventContextField  # noqa: PLC0415
        from ..models.notification_event_default_templates import NotificationEventDefaultTemplates  # noqa: PLC0415
        from ..models.notification_event_sample_context import NotificationEventSampleContext  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        label = d.pop("label")

        description = d.pop("description")

        category = d.pop("category")

        enabled = d.pop("enabled")

        context = []
        _context = d.pop("context")
        for context_item_data in _context:
            context_item = NotificationEventContextField.from_dict(context_item_data)

            context.append(context_item)

        filterable = cast(list[str], d.pop("filterable"))

        sample_context = NotificationEventSampleContext.from_dict(d.pop("sample_context"))

        default_templates = NotificationEventDefaultTemplates.from_dict(d.pop("default_templates"))

        message_editable = d.pop("message_editable")

        notification_event = cls(
            key=key,
            label=label,
            description=description,
            category=category,
            enabled=enabled,
            context=context,
            filterable=filterable,
            sample_context=sample_context,
            default_templates=default_templates,
            message_editable=message_editable,
        )

        notification_event.additional_properties = d
        return notification_event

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
