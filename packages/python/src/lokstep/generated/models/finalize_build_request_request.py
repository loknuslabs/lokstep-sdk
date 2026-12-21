from __future__ import annotations

import json
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.algorithm_enum import AlgorithmEnum, check_algorithm_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.finalize_build_request_request_files import FinalizeBuildRequestRequestFiles


T = TypeVar("T", bound="FinalizeBuildRequestRequest")


@_attrs_define
class FinalizeBuildRequestRequest:
    """
    Attributes:
        algorithm (AlgorithmEnum): * `sha256` - sha256
        files (FinalizeBuildRequestRequestFiles): Protected files: path relative to /app -> sha256 hex or link:<target>.
        runtime_manifest_sha256 (str):
        include (list[str] | Unset):
        exclude (list[str] | Unset):
    """

    algorithm: AlgorithmEnum
    files: FinalizeBuildRequestRequestFiles
    runtime_manifest_sha256: str
    include: list[str] | Unset = UNSET
    exclude: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        algorithm: str = self.algorithm

        files = self.files.to_dict()

        runtime_manifest_sha256 = self.runtime_manifest_sha256

        include: list[str] | Unset = UNSET
        if not isinstance(self.include, Unset):
            include = self.include

        exclude: list[str] | Unset = UNSET
        if not isinstance(self.exclude, Unset):
            exclude = self.exclude

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "algorithm": algorithm,
                "files": files,
                "runtime_manifest_sha256": runtime_manifest_sha256,
            }
        )
        if include is not UNSET:
            field_dict["include"] = include
        if exclude is not UNSET:
            field_dict["exclude"] = exclude

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("algorithm", (None, str(self.algorithm).encode(), "text/plain")))

        files.append(
            ("files", (None, json.dumps(self.files.to_dict()).encode(), "application/json"))
        )

        files.append(
            (
                "runtime_manifest_sha256",
                (None, str(self.runtime_manifest_sha256).encode(), "text/plain"),
            )
        )

        if not isinstance(self.include, Unset):
            for include_item_element in self.include:
                files.append(("include", (None, str(include_item_element).encode(), "text/plain")))

        if not isinstance(self.exclude, Unset):
            for exclude_item_element in self.exclude:
                files.append(("exclude", (None, str(exclude_item_element).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.finalize_build_request_request_files import FinalizeBuildRequestRequestFiles  # noqa: PLC0415

        d = dict(src_dict)
        algorithm = check_algorithm_enum(d.pop("algorithm"))

        files = FinalizeBuildRequestRequestFiles.from_dict(d.pop("files"))

        runtime_manifest_sha256 = d.pop("runtime_manifest_sha256")

        include = cast(list[str], d.pop("include", UNSET))

        exclude = cast(list[str], d.pop("exclude", UNSET))

        finalize_build_request_request = cls(
            algorithm=algorithm,
            files=files,
            runtime_manifest_sha256=runtime_manifest_sha256,
            include=include,
            exclude=exclude,
        )

        finalize_build_request_request.additional_properties = d
        return finalize_build_request_request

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
