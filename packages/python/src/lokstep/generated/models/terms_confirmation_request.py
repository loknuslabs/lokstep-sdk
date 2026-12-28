from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types

T = TypeVar("T", bound="TermsConfirmationRequest")


@_attrs_define
class TermsConfirmationRequest:
    """The two confirmations and the version they are about.

    Attributes:
        version (str): The version the person was shown.
        accept_terms (bool): Accepts the terms and privacy policy. Must be true.
        confirm_adult_in_us (bool): Confirms being 18 or over and in the United States. Must be true.
    """

    version: str
    accept_terms: bool
    confirm_adult_in_us: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        accept_terms = self.accept_terms

        confirm_adult_in_us = self.confirm_adult_in_us

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "accept_terms": accept_terms,
                "confirm_adult_in_us": confirm_adult_in_us,
            }
        )

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("version", (None, str(self.version).encode(), "text/plain")))

        files.append(("accept_terms", (None, str(self.accept_terms).encode(), "text/plain")))

        files.append(
            ("confirm_adult_in_us", (None, str(self.confirm_adult_in_us).encode(), "text/plain"))
        )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        accept_terms = d.pop("accept_terms")

        confirm_adult_in_us = d.pop("confirm_adult_in_us")

        terms_confirmation_request = cls(
            version=version,
            accept_terms=accept_terms,
            confirm_adult_in_us=confirm_adult_in_us,
        )

        terms_confirmation_request.additional_properties = d
        return terms_confirmation_request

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
