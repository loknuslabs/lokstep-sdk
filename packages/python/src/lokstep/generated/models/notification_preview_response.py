from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.notification_preview_kind import NotificationPreviewKind
    from ..models.notification_preview_response_payload import NotificationPreviewResponsePayload


T = TypeVar("T", bound="NotificationPreviewResponse")


@_attrs_define
class NotificationPreviewResponse:
    """
    Attributes:
        payload (NotificationPreviewResponsePayload): The exact provider payload that would be sent.
        preview (NotificationPreviewKind):
        warnings (list[str]):
        source (str):
    """

    payload: NotificationPreviewResponsePayload
    preview: NotificationPreviewKind
    warnings: list[str]
    source: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_preview_kind import NotificationPreviewKind  # noqa: PLC0415
        from ..models.notification_preview_response_payload import (
            NotificationPreviewResponsePayload,
        )  # noqa: PLC0415

        payload = self.payload.to_dict()

        preview = self.preview.to_dict()

        warnings = self.warnings

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "payload": payload,
                "preview": preview,
                "warnings": warnings,
                "source": source,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_preview_kind import NotificationPreviewKind  # noqa: PLC0415
        from ..models.notification_preview_response_payload import (
            NotificationPreviewResponsePayload,
        )  # noqa: PLC0415

        d = dict(src_dict)
        payload = NotificationPreviewResponsePayload.from_dict(d.pop("payload"))

        preview = NotificationPreviewKind.from_dict(d.pop("preview"))

        warnings = cast(list[str], d.pop("warnings"))

        source = d.pop("source")

        notification_preview_response = cls(
            payload=payload,
            preview=preview,
            warnings=warnings,
            source=source,
        )

        notification_preview_response.additional_properties = d
        return notification_preview_response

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
