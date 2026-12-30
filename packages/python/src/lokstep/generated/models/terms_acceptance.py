from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TermsAcceptance")


@_attrs_define
class TermsAcceptance:
    """
    Attributes:
        id (int):
        email (str):
        version (str):
        text_of (str): The app whose text it is. Empty for LokSTEP's.
        app_name (str):
        confirmed_adult_in_us (bool): Confirmed being 18 or over and in the United States.
        accepted_at (datetime.datetime):
    """

    id: int
    email: str
    version: str
    text_of: str
    app_name: str
    confirmed_adult_in_us: bool
    accepted_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        email = self.email

        version = self.version

        text_of = self.text_of

        app_name = self.app_name

        confirmed_adult_in_us = self.confirmed_adult_in_us

        accepted_at = self.accepted_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "email": email,
                "version": version,
                "text_of": text_of,
                "app_name": app_name,
                "confirmed_adult_in_us": confirmed_adult_in_us,
                "accepted_at": accepted_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        email = d.pop("email")

        version = d.pop("version")

        text_of = d.pop("text_of")

        app_name = d.pop("app_name")

        confirmed_adult_in_us = d.pop("confirmed_adult_in_us")

        accepted_at = datetime.datetime.fromisoformat(d.pop("accepted_at"))

        terms_acceptance = cls(
            id=id,
            email=email,
            version=version,
            text_of=text_of,
            app_name=app_name,
            confirmed_adult_in_us=confirmed_adult_in_us,
            accepted_at=accepted_at,
        )

        terms_acceptance.additional_properties = d
        return terms_acceptance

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
