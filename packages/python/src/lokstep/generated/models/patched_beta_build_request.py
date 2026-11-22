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


T = TypeVar("T", bound="PatchedBetaBuildRequest")


@_attrs_define
class PatchedBetaBuildRequest:
    """
    Attributes:
        beta_program (UUID | Unset):
        build (UUID | Unset):
        is_required (bool | Unset):
        is_primary (bool | Unset):
        release_notes (str | Unset):
        available_at (datetime.datetime | None | Unset):
    """

    beta_program: UUID | Unset = UNSET
    build: UUID | Unset = UNSET
    is_required: bool | Unset = UNSET
    is_primary: bool | Unset = UNSET
    release_notes: str | Unset = UNSET
    available_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        beta_program: str | Unset = UNSET
        if not isinstance(self.beta_program, Unset):
            beta_program = str(self.beta_program)

        build: str | Unset = UNSET
        if not isinstance(self.build, Unset):
            build = str(self.build)

        is_required = self.is_required

        is_primary = self.is_primary

        release_notes = self.release_notes

        available_at: None | str | Unset
        if isinstance(self.available_at, Unset):
            available_at = UNSET
        elif isinstance(self.available_at, datetime.datetime):
            available_at = self.available_at.isoformat()
        else:
            available_at = self.available_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if beta_program is not UNSET:
            field_dict["beta_program"] = beta_program
        if build is not UNSET:
            field_dict["build"] = build
        if is_required is not UNSET:
            field_dict["is_required"] = is_required
        if is_primary is not UNSET:
            field_dict["is_primary"] = is_primary
        if release_notes is not UNSET:
            field_dict["release_notes"] = release_notes
        if available_at is not UNSET:
            field_dict["available_at"] = available_at

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.beta_program, Unset):
            files.append(("beta_program", (None, str(self.beta_program), "text/plain")))

        if not isinstance(self.build, Unset):
            files.append(("build", (None, str(self.build), "text/plain")))

        if not isinstance(self.is_required, Unset):
            files.append(("is_required", (None, str(self.is_required).encode(), "text/plain")))

        if not isinstance(self.is_primary, Unset):
            files.append(("is_primary", (None, str(self.is_primary).encode(), "text/plain")))

        if not isinstance(self.release_notes, Unset):
            files.append(("release_notes", (None, str(self.release_notes).encode(), "text/plain")))

        if not isinstance(self.available_at, Unset):
            if isinstance(self.available_at, datetime.datetime):
                files.append(
                    ("available_at", (None, self.available_at.isoformat().encode(), "text/plain"))
                )
            else:
                files.append(
                    ("available_at", (None, str(self.available_at).encode(), "text/plain"))
                )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _beta_program = d.pop("beta_program", UNSET)
        beta_program: UUID | Unset
        if isinstance(_beta_program, Unset):
            beta_program = UNSET
        else:
            beta_program = UUID(_beta_program)

        _build = d.pop("build", UNSET)
        build: UUID | Unset
        if isinstance(_build, Unset):
            build = UNSET
        else:
            build = UUID(_build)

        is_required = d.pop("is_required", UNSET)

        is_primary = d.pop("is_primary", UNSET)

        release_notes = d.pop("release_notes", UNSET)

        def _parse_available_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                available_at_type_0 = datetime.datetime.fromisoformat(data)

                return available_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        available_at = _parse_available_at(d.pop("available_at", UNSET))

        patched_beta_build_request = cls(
            beta_program=beta_program,
            build=build,
            is_required=is_required,
            is_primary=is_primary,
            release_notes=release_notes,
            available_at=available_at,
        )

        patched_beta_build_request.additional_properties = d
        return patched_beta_build_request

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
