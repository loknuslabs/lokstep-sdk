from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="NotificationProviderCapabilities")


@_attrs_define
class NotificationProviderCapabilities:
    """
    Attributes:
        template_mode (bool):
        raw_mode (bool):
        verify (bool):
        preview_kind (str):
    """

    template_mode: bool
    raw_mode: bool
    verify: bool
    preview_kind: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        template_mode = self.template_mode

        raw_mode = self.raw_mode

        verify = self.verify

        preview_kind = self.preview_kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "template_mode": template_mode,
                "raw_mode": raw_mode,
                "verify": verify,
                "preview_kind": preview_kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        template_mode = d.pop("template_mode")

        raw_mode = d.pop("raw_mode")

        verify = d.pop("verify")

        preview_kind = d.pop("preview_kind")

        notification_provider_capabilities = cls(
            template_mode=template_mode,
            raw_mode=raw_mode,
            verify=verify,
            preview_kind=preview_kind,
        )

        notification_provider_capabilities.additional_properties = d
        return notification_provider_capabilities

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
