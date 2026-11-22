from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="BetaInvitationBulkRequest")


@_attrs_define
class BetaInvitationBulkRequest:
    """
    Attributes:
        beta_program (UUID):
        emails (list[str]):
        expires_at (datetime.datetime | Unset):
    """

    beta_program: UUID
    emails: list[str]
    expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        beta_program = str(self.beta_program)

        emails = self.emails

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "beta_program": beta_program,
                "emails": emails,
            }
        )
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("beta_program", (None, str(self.beta_program), "text/plain")))

        for emails_item_element in self.emails:
            files.append(("emails", (None, str(emails_item_element).encode(), "text/plain")))

        if not isinstance(self.expires_at, Unset):
            files.append(("expires_at", (None, self.expires_at.isoformat().encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        beta_program = UUID(d.pop("beta_program"))

        emails = cast(list[str], d.pop("emails"))

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        beta_invitation_bulk_request = cls(
            beta_program=beta_program,
            emails=emails,
            expires_at=expires_at,
        )

        beta_invitation_bulk_request.additional_properties = d
        return beta_invitation_bulk_request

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
