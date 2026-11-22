from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.organization_member_role_enum import check_organization_member_role_enum
from ..models.organization_member_role_enum import OrganizationMemberRoleEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="OrganizationMember")


@_attrs_define
class OrganizationMember:
    """
    Attributes:
        id (UUID):
        organization (UUID):
        user (int):
        invited_at (datetime.datetime):
        role (OrganizationMemberRoleEnum | Unset): * `owner` - Owner
            * `admin` - Admin
            * `developer` - Developer
            * `viewer` - Viewer
        joined_at (datetime.datetime | None | Unset):
    """

    id: UUID
    organization: UUID
    user: int
    invited_at: datetime.datetime
    role: OrganizationMemberRoleEnum | Unset = UNSET
    joined_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        organization = str(self.organization)

        user = self.user

        invited_at = self.invited_at.isoformat()

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role

        joined_at: None | str | Unset
        if isinstance(self.joined_at, Unset):
            joined_at = UNSET
        elif isinstance(self.joined_at, datetime.datetime):
            joined_at = self.joined_at.isoformat()
        else:
            joined_at = self.joined_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization": organization,
                "user": user,
                "invited_at": invited_at,
            }
        )
        if role is not UNSET:
            field_dict["role"] = role
        if joined_at is not UNSET:
            field_dict["joined_at"] = joined_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        organization = UUID(d.pop("organization"))

        user = d.pop("user")

        invited_at = datetime.datetime.fromisoformat(d.pop("invited_at"))

        _role = d.pop("role", UNSET)
        role: OrganizationMemberRoleEnum | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = check_organization_member_role_enum(_role)

        def _parse_joined_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                joined_at_type_0 = datetime.datetime.fromisoformat(data)

                return joined_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        joined_at = _parse_joined_at(d.pop("joined_at", UNSET))

        organization_member = cls(
            id=id,
            organization=organization,
            user=user,
            invited_at=invited_at,
            role=role,
            joined_at=joined_at,
        )

        organization_member.additional_properties = d
        return organization_member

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
