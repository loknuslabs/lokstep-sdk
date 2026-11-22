from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.beta_invitation_status_enum import BetaInvitationStatusEnum
from ..models.beta_invitation_status_enum import check_beta_invitation_status_enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="BetaInvitation")


@_attrs_define
class BetaInvitation:
    """
    Attributes:
        id (UUID):
        beta_program (UUID):
        email (str):
        token (None | str):
        status (BetaInvitationStatusEnum): * `pending` - Pending
            * `accepted` - Accepted
            * `expired` - Expired
            * `revoked` - Revoked Default: 'pending'.
        invited_by (int | None):
        accepted_at (datetime.datetime | None):
        expires_at (datetime.datetime):
        revoked_at (datetime.datetime | None):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        tester (None | Unset | UUID):
    """

    id: UUID
    beta_program: UUID
    email: str
    token: None | str
    invited_by: int | None
    accepted_at: datetime.datetime | None
    expires_at: datetime.datetime
    revoked_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    status: BetaInvitationStatusEnum = "pending"
    tester: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        beta_program = str(self.beta_program)

        email = self.email

        token: None | str
        token = self.token

        status: str = self.status

        invited_by: int | None
        invited_by = self.invited_by

        accepted_at: None | str
        if isinstance(self.accepted_at, datetime.datetime):
            accepted_at = self.accepted_at.isoformat()
        else:
            accepted_at = self.accepted_at

        expires_at = self.expires_at.isoformat()

        revoked_at: None | str
        if isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        tester: None | str | Unset
        if isinstance(self.tester, Unset):
            tester = UNSET
        elif isinstance(self.tester, UUID):
            tester = str(self.tester)
        else:
            tester = self.tester

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "beta_program": beta_program,
                "email": email,
                "token": token,
                "status": status,
                "invited_by": invited_by,
                "accepted_at": accepted_at,
                "expires_at": expires_at,
                "revoked_at": revoked_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if tester is not UNSET:
            field_dict["tester"] = tester

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        beta_program = UUID(d.pop("beta_program"))

        email = d.pop("email")

        def _parse_token(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        token = _parse_token(d.pop("token"))

        status = check_beta_invitation_status_enum(d.pop("status"))

        def _parse_invited_by(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        invited_by = _parse_invited_by(d.pop("invited_by"))

        def _parse_accepted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_at_type_0 = datetime.datetime.fromisoformat(data)

                return accepted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        accepted_at = _parse_accepted_at(d.pop("accepted_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        def _parse_revoked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_tester(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tester_type_0 = UUID(data)

                return tester_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        tester = _parse_tester(d.pop("tester", UNSET))

        beta_invitation = cls(
            id=id,
            beta_program=beta_program,
            email=email,
            token=token,
            status=status,
            invited_by=invited_by,
            accepted_at=accepted_at,
            expires_at=expires_at,
            revoked_at=revoked_at,
            created_at=created_at,
            updated_at=updated_at,
            tester=tester,
        )

        beta_invitation.additional_properties = d
        return beta_invitation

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
