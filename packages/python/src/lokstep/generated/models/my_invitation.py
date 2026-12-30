from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.my_invitation_kind_enum import MyInvitationKindEnum, check_my_invitation_kind_enum

T = TypeVar("T", bound="MyInvitation")


@_attrs_define
class MyInvitation:
    """An invitation as the invited person sees it. ``name`` is the organization or the app.

    Attributes:
        id (UUID):
        kind (MyInvitationKindEnum): * `organization` - organization
            * `app` - app
        name (str):
        organization_name (str):
        role (str):
        created_at (datetime.datetime):
        expires_at (datetime.datetime):
    """

    id: UUID
    kind: MyInvitationKindEnum
    name: str
    organization_name: str
    role: str
    created_at: datetime.datetime
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind: str = self.kind

        name = self.name

        organization_name = self.organization_name

        role = self.role

        created_at = self.created_at.isoformat()

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "name": name,
                "organization_name": organization_name,
                "role": role,
                "created_at": created_at,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = check_my_invitation_kind_enum(d.pop("kind"))

        name = d.pop("name")

        organization_name = d.pop("organization_name")

        role = d.pop("role")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        my_invitation = cls(
            id=id,
            kind=kind,
            name=name,
            organization_name=organization_name,
            role=role,
            created_at=created_at,
            expires_at=expires_at,
        )

        my_invitation.additional_properties = d
        return my_invitation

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
