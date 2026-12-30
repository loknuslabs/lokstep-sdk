from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MyBetaInvitation")


@_attrs_define
class MyBetaInvitation:
    """A beta invitation as the invited person sees it.

    Attributes:
        id (UUID):
        app (UUID): Accepting needs the current terms of this app.
        app_name (str):
        organization_name (str):
        program_name (str):
        program_description (str):
        program_paused (bool): It can be accepted once the program runs again.
        created_at (datetime.datetime):
        expires_at (datetime.datetime):
    """

    id: UUID
    app: UUID
    app_name: str
    organization_name: str
    program_name: str
    program_description: str
    program_paused: bool
    created_at: datetime.datetime
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        app_name = self.app_name

        organization_name = self.organization_name

        program_name = self.program_name

        program_description = self.program_description

        program_paused = self.program_paused

        created_at = self.created_at.isoformat()

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "app_name": app_name,
                "organization_name": organization_name,
                "program_name": program_name,
                "program_description": program_description,
                "program_paused": program_paused,
                "created_at": created_at,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        app_name = d.pop("app_name")

        organization_name = d.pop("organization_name")

        program_name = d.pop("program_name")

        program_description = d.pop("program_description")

        program_paused = d.pop("program_paused")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        my_beta_invitation = cls(
            id=id,
            app=app,
            app_name=app_name,
            organization_name=organization_name,
            program_name=program_name,
            program_description=program_description,
            program_paused=program_paused,
            created_at=created_at,
            expires_at=expires_at,
        )

        my_beta_invitation.additional_properties = d
        return my_beta_invitation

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
