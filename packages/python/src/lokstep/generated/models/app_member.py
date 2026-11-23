from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.role_8_ea_enum import Role8EaEnum, check_role_8_ea_enum
from ..models.source_enum import SourceEnum, check_source_enum
from ..models.status_e75_enum import StatusE75Enum, check_status_e75_enum

if TYPE_CHECKING:
    from ..models.app_member_user import AppMemberUser


T = TypeVar("T", bound="AppMember")


@_attrs_define
class AppMember:
    """
    Attributes:
        id (UUID):
        app (UUID):
        app_name (str):
        user (AppMemberUser):
        role (Role8EaEnum): * `admin` - Admin
            * `developer` - Developer
            * `beta_tester` - Beta tester
            * `user` - User
        status (StatusE75Enum): * `active` - Active
            * `suspended` - Suspended
        source (SourceEnum): * `manual` - Manual
            * `beta_program` - Beta program
            * `group_backfill` - Group backfill
            * `invitation` - Invitation
        granted_by (None | str):
        effective_role (None | str):
        effective_role_source (None | str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
    """

    id: UUID
    app: UUID
    app_name: str
    user: AppMemberUser
    role: Role8EaEnum
    status: StatusE75Enum
    source: SourceEnum
    granted_by: None | str
    effective_role: None | str
    effective_role_source: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        app_name = self.app_name

        user = self.user.to_dict()

        role: str = self.role

        status: str = self.status

        source: str = self.source

        granted_by: None | str
        granted_by = self.granted_by

        effective_role: None | str
        effective_role = self.effective_role

        effective_role_source: None | str
        effective_role_source = self.effective_role_source

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "app_name": app_name,
                "user": user,
                "role": role,
                "status": status,
                "source": source,
                "granted_by": granted_by,
                "effective_role": effective_role,
                "effective_role_source": effective_role_source,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_member_user import AppMemberUser  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        app_name = d.pop("app_name")

        user = AppMemberUser.from_dict(d.pop("user"))

        role = check_role_8_ea_enum(d.pop("role"))

        status = check_status_e75_enum(d.pop("status"))

        source = check_source_enum(d.pop("source"))

        def _parse_granted_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        granted_by = _parse_granted_by(d.pop("granted_by"))

        def _parse_effective_role(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        effective_role = _parse_effective_role(d.pop("effective_role"))

        def _parse_effective_role_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        effective_role_source = _parse_effective_role_source(d.pop("effective_role_source"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        app_member = cls(
            id=id,
            app=app,
            app_name=app_name,
            user=user,
            role=role,
            status=status,
            source=source,
            granted_by=granted_by,
            effective_role=effective_role,
            effective_role_source=effective_role_source,
            created_at=created_at,
            updated_at=updated_at,
        )

        app_member.additional_properties = d
        return app_member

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
