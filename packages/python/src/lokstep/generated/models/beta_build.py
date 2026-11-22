from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="BetaBuild")


@_attrs_define
class BetaBuild:
    """
    Attributes:
        id (UUID):
        beta_program (UUID):
        build (UUID):
        assigned_at (datetime.datetime):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        is_required (bool | Unset):
        is_primary (bool | Unset):
        release_notes (str | Unset):
        available_at (datetime.datetime | None | Unset):
    """

    id: UUID
    beta_program: UUID
    build: UUID
    assigned_at: datetime.datetime
    created_at: datetime.datetime
    updated_at: datetime.datetime
    is_required: bool | Unset = UNSET
    is_primary: bool | Unset = UNSET
    release_notes: str | Unset = UNSET
    available_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        beta_program = str(self.beta_program)

        build = str(self.build)

        assigned_at = self.assigned_at.isoformat()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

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
        field_dict.update(
            {
                "id": id,
                "beta_program": beta_program,
                "build": build,
                "assigned_at": assigned_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if is_required is not UNSET:
            field_dict["is_required"] = is_required
        if is_primary is not UNSET:
            field_dict["is_primary"] = is_primary
        if release_notes is not UNSET:
            field_dict["release_notes"] = release_notes
        if available_at is not UNSET:
            field_dict["available_at"] = available_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        beta_program = UUID(d.pop("beta_program"))

        build = UUID(d.pop("build"))

        assigned_at = datetime.datetime.fromisoformat(d.pop("assigned_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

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

        beta_build = cls(
            id=id,
            beta_program=beta_program,
            build=build,
            assigned_at=assigned_at,
            created_at=created_at,
            updated_at=updated_at,
            is_required=is_required,
            is_primary=is_primary,
            release_notes=release_notes,
            available_at=available_at,
        )

        beta_build.additional_properties = d
        return beta_build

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
