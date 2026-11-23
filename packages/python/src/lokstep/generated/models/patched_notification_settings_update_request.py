from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.patched_notification_settings_update_request_values import (
        PatchedNotificationSettingsUpdateRequestValues,
    )


T = TypeVar("T", bound="PatchedNotificationSettingsUpdateRequest")


@_attrs_define
class PatchedNotificationSettingsUpdateRequest:
    """
    Attributes:
        values (PatchedNotificationSettingsUpdateRequestValues | Unset): Setting key to value. Send null to remove the
            saved value. Allowed keys: enabled, dry_run, disabled_events, max_sends_per_hour_application.
    """

    values: PatchedNotificationSettingsUpdateRequestValues | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.patched_notification_settings_update_request_values import (
            PatchedNotificationSettingsUpdateRequestValues,
        )  # noqa: PLC0415

        values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        from ..models.patched_notification_settings_update_request_values import (
            PatchedNotificationSettingsUpdateRequestValues,
        )  # noqa: PLC0415

        files: types.RequestFiles = []

        if not isinstance(self.values, Unset):
            files.append(
                ("values", (None, json.dumps(self.values.to_dict()).encode(), "application/json"))
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.patched_notification_settings_update_request_values import (
            PatchedNotificationSettingsUpdateRequestValues,
        )  # noqa: PLC0415

        d = dict(src_dict)
        _values = d.pop("values", UNSET)
        values: PatchedNotificationSettingsUpdateRequestValues | Unset
        if isinstance(_values, Unset):
            values = UNSET
        else:
            values = PatchedNotificationSettingsUpdateRequestValues.from_dict(_values)

        patched_notification_settings_update_request = cls(
            values=values,
        )

        patched_notification_settings_update_request.additional_properties = d
        return patched_notification_settings_update_request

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
