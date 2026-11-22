from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import UNSET, Unset


T = TypeVar("T", bound="PatchedLicenseKeyAndChecksumValidateRequest")


@_attrs_define
class PatchedLicenseKeyAndChecksumValidateRequest:
    """
    Attributes:
        license_key (str | Unset):
        machine_id (str | Unset):
        build_checksum (str | Unset):
    """

    license_key: str | Unset = UNSET
    machine_id: str | Unset = UNSET
    build_checksum: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        license_key = self.license_key

        machine_id = self.machine_id

        build_checksum = self.build_checksum

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if license_key is not UNSET:
            field_dict["license_key"] = license_key
        if machine_id is not UNSET:
            field_dict["machine_id"] = machine_id
        if build_checksum is not UNSET:
            field_dict["build_checksum"] = build_checksum

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.license_key, Unset):
            files.append(("license_key", (None, str(self.license_key).encode(), "text/plain")))

        if not isinstance(self.machine_id, Unset):
            files.append(("machine_id", (None, str(self.machine_id).encode(), "text/plain")))

        if not isinstance(self.build_checksum, Unset):
            files.append(
                ("build_checksum", (None, str(self.build_checksum).encode(), "text/plain"))
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        license_key = d.pop("license_key", UNSET)

        machine_id = d.pop("machine_id", UNSET)

        build_checksum = d.pop("build_checksum", UNSET)

        patched_license_key_and_checksum_validate_request = cls(
            license_key=license_key,
            machine_id=machine_id,
            build_checksum=build_checksum,
        )

        patched_license_key_and_checksum_validate_request.additional_properties = d
        return patched_license_key_and_checksum_validate_request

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
