from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.group import Group


T = TypeVar("T", bound="Account")


@_attrs_define
class Account:
    """The signed-in person's own account.

    Attributes:
        email (str):
        email_verified (bool):
        is_staff (bool): Designates whether the user can log into this admin site.
        is_active (bool): Designates whether this user should be treated as active. Unselect this instead of deleting
            accounts.
        date_joined (datetime.datetime):
        groups (list[Group]):
        first_name (str | Unset):
        last_name (str | Unset):
        pending_email (str | Unset): The address they asked to change to, until they confirm it.
    """

    email: str
    email_verified: bool
    is_staff: bool
    is_active: bool
    date_joined: datetime.datetime
    groups: list[Group]
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    pending_email: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        email_verified = self.email_verified

        is_staff = self.is_staff

        is_active = self.is_active

        date_joined = self.date_joined.isoformat()

        groups = []
        for groups_item_data in self.groups:
            groups_item = groups_item_data.to_dict()
            groups.append(groups_item)

        first_name = self.first_name

        last_name = self.last_name

        pending_email = self.pending_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "email_verified": email_verified,
                "is_staff": is_staff,
                "is_active": is_active,
                "date_joined": date_joined,
                "groups": groups,
            }
        )
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if pending_email is not UNSET:
            field_dict["pending_email"] = pending_email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group import Group  # noqa: PLC0415

        d = dict(src_dict)
        email = d.pop("email")

        email_verified = d.pop("email_verified")

        is_staff = d.pop("is_staff")

        is_active = d.pop("is_active")

        date_joined = datetime.datetime.fromisoformat(d.pop("date_joined"))

        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = Group.from_dict(groups_item_data)

            groups.append(groups_item)

        first_name = d.pop("first_name", UNSET)

        last_name = d.pop("last_name", UNSET)

        pending_email = d.pop("pending_email", UNSET)

        account = cls(
            email=email,
            email_verified=email_verified,
            is_staff=is_staff,
            is_active=is_active,
            date_joined=date_joined,
            groups=groups,
            first_name=first_name,
            last_name=last_name,
            pending_email=pending_email,
        )

        account.additional_properties = d
        return account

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
