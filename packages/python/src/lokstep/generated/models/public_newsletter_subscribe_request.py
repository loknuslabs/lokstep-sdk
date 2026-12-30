from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="PublicNewsletterSubscribeRequest")


@_attrs_define
class PublicNewsletterSubscribeRequest:
    """Anonymous subscribe request. Only the app and the address are kept; nothing else can be set.

    Attributes:
        app (UUID):
        email (str):
        captcha_token (str | Unset): The answer of Cloudflare Turnstile, for apps that need it.
    """

    app: UUID
    email: str
    captcha_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app = str(self.app)

        email = self.email

        captcha_token = self.captcha_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app": app,
                "email": email,
            }
        )
        if captcha_token is not UNSET:
            field_dict["captcha_token"] = captcha_token

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("app", (None, str(self.app), "text/plain")))

        files.append(("email", (None, str(self.email).encode(), "text/plain")))

        if not isinstance(self.captcha_token, Unset):
            files.append(("captcha_token", (None, str(self.captcha_token).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app = UUID(d.pop("app"))

        email = d.pop("email")

        captcha_token = d.pop("captcha_token", UNSET)

        public_newsletter_subscribe_request = cls(
            app=app,
            email=email,
            captcha_token=captcha_token,
        )

        public_newsletter_subscribe_request.additional_properties = d
        return public_newsletter_subscribe_request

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
