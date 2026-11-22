from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import UNSET, Unset


T = TypeVar("T", bound="PatchedBuildVersionCompatibilityRequest")


@_attrs_define
class PatchedBuildVersionCompatibilityRequest:
    """
    Attributes:
        server_version (str | Unset):
        client_version (str | Unset):
    """

    server_version: str | Unset = UNSET
    client_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        server_version = self.server_version

        client_version = self.client_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if server_version is not UNSET:
            field_dict["server_version"] = server_version
        if client_version is not UNSET:
            field_dict["client_version"] = client_version

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.server_version, Unset):
            files.append(
                ("server_version", (None, str(self.server_version).encode(), "text/plain"))
            )

        if not isinstance(self.client_version, Unset):
            files.append(
                ("client_version", (None, str(self.client_version).encode(), "text/plain"))
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        server_version = d.pop("server_version", UNSET)

        client_version = d.pop("client_version", UNSET)

        patched_build_version_compatibility_request = cls(
            server_version=server_version,
            client_version=client_version,
        )

        patched_build_version_compatibility_request.additional_properties = d
        return patched_build_version_compatibility_request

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
