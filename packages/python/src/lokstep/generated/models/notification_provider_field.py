from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast


T = TypeVar("T", bound="NotificationProviderField")


@_attrs_define
class NotificationProviderField:
    """
    Attributes:
        name (str):
        type_ (str):
        label (str):
        required (bool):
        secret (bool):
        choices (list[str] | Unset):
        help_ (str | Unset):
        max_length (int | None | Unset):
    """

    name: str
    type_: str
    label: str
    required: bool
    secret: bool
    choices: list[str] | Unset = UNSET
    help_: str | Unset = UNSET
    max_length: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        label = self.label

        required = self.required

        secret = self.secret

        choices: list[str] | Unset = UNSET
        if not isinstance(self.choices, Unset):
            choices = self.choices

        help_ = self.help_

        max_length: int | None | Unset
        if isinstance(self.max_length, Unset):
            max_length = UNSET
        else:
            max_length = self.max_length

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type": type_,
                "label": label,
                "required": required,
                "secret": secret,
            }
        )
        if choices is not UNSET:
            field_dict["choices"] = choices
        if help_ is not UNSET:
            field_dict["help"] = help_
        if max_length is not UNSET:
            field_dict["max_length"] = max_length

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = d.pop("type")

        label = d.pop("label")

        required = d.pop("required")

        secret = d.pop("secret")

        choices = cast(list[str], d.pop("choices", UNSET))

        help_ = d.pop("help", UNSET)

        def _parse_max_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_length = _parse_max_length(d.pop("max_length", UNSET))

        notification_provider_field = cls(
            name=name,
            type_=type_,
            label=label,
            required=required,
            secret=secret,
            choices=choices,
            help_=help_,
            max_length=max_length,
        )

        notification_provider_field.additional_properties = d
        return notification_provider_field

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
