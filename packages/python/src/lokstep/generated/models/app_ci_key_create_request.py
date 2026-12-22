from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="AppCIKeyCreateRequest")


@_attrs_define
class AppCIKeyCreateRequest:
    """
    Attributes:
        scopes (list[str]):
        allowed_channels (list[str]):
        name (str | Unset):  Default: ''.
    """

    scopes: list[str]
    allowed_channels: list[str]
    name: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scopes = self.scopes

        allowed_channels = self.allowed_channels

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scopes": scopes,
                "allowed_channels": allowed_channels,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        for scopes_item_element in self.scopes:
            files.append(("scopes", (None, str(scopes_item_element).encode(), "text/plain")))

        for allowed_channels_item_element in self.allowed_channels:
            files.append(
                (
                    "allowed_channels",
                    (None, str(allowed_channels_item_element).encode(), "text/plain"),
                )
            )

        if not isinstance(self.name, Unset):
            files.append(("name", (None, str(self.name).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        scopes = cast(list[str], d.pop("scopes"))

        allowed_channels = cast(list[str], d.pop("allowed_channels"))

        name = d.pop("name", UNSET)

        app_ci_key_create_request = cls(
            scopes=scopes,
            allowed_channels=allowed_channels,
            name=name,
        )

        app_ci_key_create_request.additional_properties = d
        return app_ci_key_create_request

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
