from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="OAuthProviderRedirect")


@_attrs_define
class OAuthProviderRedirect:
    """Headless OAuth start metadata for one provider.

    Use :meth:`for_provider` to build a validated instance from the current request.

        Attributes:
            provider (str): Provider id (e.g. google, github)
            redirect_url (str): POST target for allauth headless browser provider redirect
            callback_url (str): SPA route allauth redirects to after OAuth completes. Must pass allauth `is_safe_url` and,
                when set, ``LOKDOWN_SOCIALAUTH_ALLOWED_CALLBACK_ORIGINS``.
            redirect_method (str): HTTP method for redirect_url (always "POST" for headless browser flow)
    """

    provider: str
    redirect_url: str
    callback_url: str
    redirect_method: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        redirect_url = self.redirect_url

        callback_url = self.callback_url

        redirect_method = self.redirect_method

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "redirect_url": redirect_url,
                "callback_url": callback_url,
                "redirect_method": redirect_method,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        redirect_url = d.pop("redirect_url")

        callback_url = d.pop("callback_url")

        redirect_method = d.pop("redirect_method")

        o_auth_provider_redirect = cls(
            provider=provider,
            redirect_url=redirect_url,
            callback_url=callback_url,
            redirect_method=redirect_method,
        )

        o_auth_provider_redirect.additional_properties = d
        return o_auth_provider_redirect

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
