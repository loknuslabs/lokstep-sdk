from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TermsVersion")


@_attrs_define
class TermsVersion:
    """
    Attributes:
        version (str):
        app_name (str): Empty for LokSTEP's own text.
        terms_url (str):
        privacy_url (str):
        published_at (datetime.datetime):
    """

    version: str
    app_name: str
    terms_url: str
    privacy_url: str
    published_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        app_name = self.app_name

        terms_url = self.terms_url

        privacy_url = self.privacy_url

        published_at = self.published_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "app_name": app_name,
                "terms_url": terms_url,
                "privacy_url": privacy_url,
                "published_at": published_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        app_name = d.pop("app_name")

        terms_url = d.pop("terms_url")

        privacy_url = d.pop("privacy_url")

        published_at = datetime.datetime.fromisoformat(d.pop("published_at"))

        terms_version = cls(
            version=version,
            app_name=app_name,
            terms_url=terms_url,
            privacy_url=privacy_url,
            published_at=published_at,
        )

        terms_version.additional_properties = d
        return terms_version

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
