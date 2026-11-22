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


T = TypeVar("T", bound="BetaTesterRequest")


@_attrs_define
class BetaTesterRequest:
    """
    Attributes:
        email (str):
        beta_program (UUID | Unset):
        user (int | None | Unset):
        name (str | Unset):
        is_active (bool | Unset):
        metadata (Any | Unset):
    """

    email: str
    beta_program: UUID | Unset = UNSET
    user: int | None | Unset = UNSET
    name: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    metadata: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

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
                "email": email,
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

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("email", (None, str(self.email).encode(), "text/plain")))

        if not isinstance(self.beta_program, Unset):
            files.append(("beta_program", (None, str(self.beta_program), "text/plain")))

        if not isinstance(self.user, Unset):
            if isinstance(self.user, int):
                files.append(("user", (None, str(self.user).encode(), "text/plain")))
            else:
                files.append(("user", (None, str(self.user).encode(), "text/plain")))

        if not isinstance(self.name, Unset):
            files.append(("name", (None, str(self.name).encode(), "text/plain")))

        if not isinstance(self.is_active, Unset):
            files.append(("is_active", (None, str(self.is_active).encode(), "text/plain")))

        if not isinstance(self.metadata, Unset):
            files.append(("metadata", (None, str(self.metadata).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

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

        beta_tester_request = cls(
            email=email,
            beta_program=beta_program,
            user=user,
            name=name,
            is_active=is_active,
            metadata=metadata,
        )

        beta_tester_request.additional_properties = d
        return beta_tester_request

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
