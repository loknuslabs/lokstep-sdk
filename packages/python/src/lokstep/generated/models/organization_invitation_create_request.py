from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.organization_member_role_enum import (
    OrganizationMemberRoleEnum,
    check_organization_member_role_enum,
)

T = TypeVar("T", bound="OrganizationInvitationCreateRequest")


@_attrs_define
class OrganizationInvitationCreateRequest:
    """
    Attributes:
        email (str):
        role (OrganizationMemberRoleEnum): * `owner` - Owner
            * `admin` - Admin
            * `developer` - Developer
            * `viewer` - Viewer
    """

    email: str
    role: OrganizationMemberRoleEnum
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        role: str = self.role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "role": role,
            }
        )

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("email", (None, str(self.email).encode(), "text/plain")))

        files.append(("role", (None, str(self.role).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        role = check_organization_member_role_enum(d.pop("role"))

        organization_invitation_create_request = cls(
            email=email,
            role=role,
        )

        organization_invitation_create_request.additional_properties = d
        return organization_invitation_create_request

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
