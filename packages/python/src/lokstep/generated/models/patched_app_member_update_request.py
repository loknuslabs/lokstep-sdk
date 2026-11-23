from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.role_8_ea_enum import Role8EaEnum, check_role_8_ea_enum
from ..models.status_e75_enum import StatusE75Enum, check_status_e75_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedAppMemberUpdateRequest")


@_attrs_define
class PatchedAppMemberUpdateRequest:
    """
    Attributes:
        role (Role8EaEnum | Unset): * `admin` - Admin
            * `developer` - Developer
            * `beta_tester` - Beta tester
            * `user` - User
        status (StatusE75Enum | Unset): * `active` - Active
            * `suspended` - Suspended
    """

    role: Role8EaEnum | Unset = UNSET
    status: StatusE75Enum | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if role is not UNSET:
            field_dict["role"] = role
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.role, Unset):
            files.append(("role", (None, str(self.role).encode(), "text/plain")))

        if not isinstance(self.status, Unset):
            files.append(("status", (None, str(self.status).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _role = d.pop("role", UNSET)
        role: Role8EaEnum | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = check_role_8_ea_enum(_role)

        _status = d.pop("status", UNSET)
        status: StatusE75Enum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_status_e75_enum(_status)

        patched_app_member_update_request = cls(
            role=role,
            status=status,
        )

        patched_app_member_update_request.additional_properties = d
        return patched_app_member_update_request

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
