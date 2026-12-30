from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedNewsletterSubscriberRequest")


@_attrs_define
class PatchedNewsletterSubscriberRequest:
    """
    Attributes:
        app (UUID | Unset):
        email (str | Unset):
        subscribed (bool | Unset): Only the person can subscribe, with the link in the confirmation email. Send `false`
            to unsubscribe them.
    """

    app: UUID | Unset = UNSET
    email: str | Unset = UNSET
    subscribed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        email = self.email

        subscribed = self.subscribed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if email is not UNSET:
            field_dict["email"] = email
        if subscribed is not UNSET:
            field_dict["subscribed"] = subscribed

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.email, Unset):
            files.append(("email", (None, str(self.email).encode(), "text/plain")))

        if not isinstance(self.subscribed, Unset):
            files.append(("subscribed", (None, str(self.subscribed).encode(), "text/plain")))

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

        email = d.pop("email", UNSET)

        subscribed = d.pop("subscribed", UNSET)

        patched_newsletter_subscriber_request = cls(
            app=app,
            email=email,
            subscribed=subscribed,
        )

        patched_newsletter_subscriber_request.additional_properties = d
        return patched_newsletter_subscriber_request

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
