from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.role_8_ea_enum import Role8EaEnum, check_role_8_ea_enum

T = TypeVar("T", bound="AppMemberBulkCreateRequest")


@_attrs_define
class AppMemberBulkCreateRequest:
    """
    Attributes:
        emails (list[str]):
        role (Role8EaEnum): * `admin` - Admin
            * `developer` - Developer
            * `beta_tester` - Beta tester
            * `user` - User
    """

    emails: list[str]
    role: Role8EaEnum
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        emails = self.emails

        role: str = self.role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "emails": emails,
                "role": role,
            }
        )

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        for emails_item_element in self.emails:
            files.append(("emails", (None, str(emails_item_element).encode(), "text/plain")))

        files.append(("role", (None, str(self.role).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        emails = cast(list[str], d.pop("emails"))

        role = check_role_8_ea_enum(d.pop("role"))

        app_member_bulk_create_request = cls(
            emails=emails,
            role=role,
        )

        app_member_bulk_create_request.additional_properties = d
        return app_member_bulk_create_request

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
