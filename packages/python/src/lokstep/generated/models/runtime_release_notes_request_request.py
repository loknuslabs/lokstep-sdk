from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="RuntimeReleaseNotesRequestRequest")


@_attrs_define
class RuntimeReleaseNotesRequestRequest:
    """
    Attributes:
        build_id (str):
        license_key (str | Unset): Needed for the notes of beta and dev builds. Without a working one they come back
            empty.
    """

    build_id: str
    license_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build_id = self.build_id

        license_key = self.license_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "build_id": build_id,
            }
        )
        if license_key is not UNSET:
            field_dict["license_key"] = license_key

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("build_id", (None, str(self.build_id).encode(), "text/plain")))

        if not isinstance(self.license_key, Unset):
            files.append(("license_key", (None, str(self.license_key).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        build_id = d.pop("build_id")

        license_key = d.pop("license_key", UNSET)

        runtime_release_notes_request_request = cls(
            build_id=build_id,
            license_key=license_key,
        )

        runtime_release_notes_request_request.additional_properties = d
        return runtime_release_notes_request_request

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
