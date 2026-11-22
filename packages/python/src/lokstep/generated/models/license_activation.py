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


T = TypeVar("T", bound="LicenseActivation")


@_attrs_define
class LicenseActivation:
    """
    Attributes:
        machine_id (str):
        activated_at (datetime.datetime):
        last_seen (datetime.datetime):
        last_accepted_build (None | Unset | UUID):
        is_active (bool | Unset):
    """

    machine_id: str
    activated_at: datetime.datetime
    last_seen: datetime.datetime
    last_accepted_build: None | Unset | UUID = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        machine_id = self.machine_id

        activated_at = self.activated_at.isoformat()

        last_seen = self.last_seen.isoformat()

        last_accepted_build: None | str | Unset
        if isinstance(self.last_accepted_build, Unset):
            last_accepted_build = UNSET
        elif isinstance(self.last_accepted_build, UUID):
            last_accepted_build = str(self.last_accepted_build)
        else:
            last_accepted_build = self.last_accepted_build

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "machine_id": machine_id,
                "activated_at": activated_at,
                "last_seen": last_seen,
            }
        )
        if last_accepted_build is not UNSET:
            field_dict["last_accepted_build"] = last_accepted_build
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        machine_id = d.pop("machine_id")

        activated_at = datetime.datetime.fromisoformat(d.pop("activated_at"))

        last_seen = datetime.datetime.fromisoformat(d.pop("last_seen"))

        def _parse_last_accepted_build(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_accepted_build_type_0 = UUID(data)

                return last_accepted_build_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        last_accepted_build = _parse_last_accepted_build(d.pop("last_accepted_build", UNSET))

        is_active = d.pop("is_active", UNSET)

        license_activation = cls(
            machine_id=machine_id,
            activated_at=activated_at,
            last_seen=last_seen,
            last_accepted_build=last_accepted_build,
            is_active=is_active,
        )

        license_activation.additional_properties = d
        return license_activation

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
