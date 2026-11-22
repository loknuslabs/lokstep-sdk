from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.beta_tester_status_enum import BetaTesterStatusEnum
from ..models.beta_tester_status_enum import check_beta_tester_status_enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="BetaTester")


@_attrs_define
class BetaTester:
    """
    Attributes:
        id (UUID):
        organization (None | UUID):
        email (str):
        status (BetaTesterStatusEnum): * `invited` - Invited
            * `active` - Active
            * `inactive` - Inactive
            * `suspended` - Suspended
            * `removed` - Removed
        invited_at (datetime.datetime):
        joined_at (datetime.datetime | None):
        last_activity_at (datetime.datetime | None):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        beta_program (UUID | Unset):
        user (int | None | Unset):
        name (str | Unset):
        is_active (bool | Unset):
        metadata (Any | Unset):
    """

    id: UUID
    organization: None | UUID
    email: str
    status: BetaTesterStatusEnum
    invited_at: datetime.datetime
    joined_at: datetime.datetime | None
    last_activity_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    beta_program: UUID | Unset = UNSET
    user: int | None | Unset = UNSET
    name: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    metadata: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        organization: None | str
        if isinstance(self.organization, UUID):
            organization = str(self.organization)
        else:
            organization = self.organization

        email = self.email

        status: str = self.status

        invited_at = self.invited_at.isoformat()

        joined_at: None | str
        if isinstance(self.joined_at, datetime.datetime):
            joined_at = self.joined_at.isoformat()
        else:
            joined_at = self.joined_at

        last_activity_at: None | str
        if isinstance(self.last_activity_at, datetime.datetime):
            last_activity_at = self.last_activity_at.isoformat()
        else:
            last_activity_at = self.last_activity_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        beta_program: str | Unset = UNSET
        if not isinstance(self.beta_program, Unset):
            beta_program = str(self.beta_program)

        user: int | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        name = self.name

        is_active = self.is_active

        metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization": organization,
                "email": email,
                "status": status,
                "invited_at": invited_at,
                "joined_at": joined_at,
                "last_activity_at": last_activity_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if beta_program is not UNSET:
            field_dict["beta_program"] = beta_program
        if user is not UNSET:
            field_dict["user"] = user
        if name is not UNSET:
            field_dict["name"] = name
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_organization(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                organization_type_0 = UUID(data)

                return organization_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        organization = _parse_organization(d.pop("organization"))

        email = d.pop("email")

        status = check_beta_tester_status_enum(d.pop("status"))

        invited_at = datetime.datetime.fromisoformat(d.pop("invited_at"))

        def _parse_joined_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                joined_at_type_0 = datetime.datetime.fromisoformat(data)

                return joined_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        joined_at = _parse_joined_at(d.pop("joined_at"))

        def _parse_last_activity_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_activity_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_activity_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_activity_at = _parse_last_activity_at(d.pop("last_activity_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _beta_program = d.pop("beta_program", UNSET)
        beta_program: UUID | Unset
        if isinstance(_beta_program, Unset):
            beta_program = UNSET
        else:
            beta_program = UUID(_beta_program)

        def _parse_user(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        name = d.pop("name", UNSET)

        is_active = d.pop("is_active", UNSET)

        metadata = d.pop("metadata", UNSET)

        beta_tester = cls(
            id=id,
            organization=organization,
            email=email,
            status=status,
            invited_at=invited_at,
            joined_at=joined_at,
            last_activity_at=last_activity_at,
            created_at=created_at,
            updated_at=updated_at,
            beta_program=beta_program,
            user=user,
            name=name,
            is_active=is_active,
            metadata=metadata,
        )

        beta_tester.additional_properties = d
        return beta_tester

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
