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
from uuid import UUID


T = TypeVar("T", bound="PatchedAppPaymentSettingsRequest")


@_attrs_define
class PatchedAppPaymentSettingsRequest:
    """
    Attributes:
        app (UUID | Unset):
        allowed_redirect_origins (list[str] | Unset):
    """

    app: UUID | Unset = UNSET
    allowed_redirect_origins: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        allowed_redirect_origins: list[str] | Unset = UNSET
        if not isinstance(self.allowed_redirect_origins, Unset):
            allowed_redirect_origins = self.allowed_redirect_origins

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if allowed_redirect_origins is not UNSET:
            field_dict["allowed_redirect_origins"] = allowed_redirect_origins

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.allowed_redirect_origins, Unset):
            for allowed_redirect_origins_item_element in self.allowed_redirect_origins:
                files.append(
                    (
                        "allowed_redirect_origins",
                        (None, str(allowed_redirect_origins_item_element).encode(), "text/plain"),
                    )
                )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _app = d.pop("app", UNSET)
        app: UUID | Unset
        if isinstance(_app, Unset):
            app = UNSET
        else:
            app = UUID(_app)

        allowed_redirect_origins = cast(list[str], d.pop("allowed_redirect_origins", UNSET))

        patched_app_payment_settings_request = cls(
            app=app,
            allowed_redirect_origins=allowed_redirect_origins,
        )

        patched_app_payment_settings_request.additional_properties = d
        return patched_app_payment_settings_request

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
