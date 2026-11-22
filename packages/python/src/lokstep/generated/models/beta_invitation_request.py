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


T = TypeVar("T", bound="BetaInvitationRequest")


@_attrs_define
class BetaInvitationRequest:
    """
    Attributes:
        beta_program (UUID):
        email (str):
        expires_at (datetime.datetime):
        tester (None | Unset | UUID):
    """

    beta_program: UUID
    email: str
    expires_at: datetime.datetime
    tester: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        beta_program = str(self.beta_program)

        email = self.email

        expires_at = self.expires_at.isoformat()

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
                "beta_program": beta_program,
                "email": email,
                "expires_at": expires_at,
            }
        )
        if tester is not UNSET:
            field_dict["tester"] = tester

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("beta_program", (None, str(self.beta_program), "text/plain")))

        files.append(("email", (None, str(self.email).encode(), "text/plain")))

        files.append(("expires_at", (None, self.expires_at.isoformat().encode(), "text/plain")))

        if not isinstance(self.tester, Unset):
            if isinstance(self.tester, UUID):
                files.append(("tester", (None, str(self.tester), "text/plain")))
            else:
                files.append(("tester", (None, str(self.tester).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        beta_program = UUID(d.pop("beta_program"))

        email = d.pop("email")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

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

        beta_invitation_request = cls(
            beta_program=beta_program,
            email=email,
            expires_at=expires_at,
            tester=tester,
        )

        beta_invitation_request.additional_properties = d
        return beta_invitation_request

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
