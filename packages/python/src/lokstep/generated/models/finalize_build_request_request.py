from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.algorithm_enum import AlgorithmEnum, check_algorithm_enum

T = TypeVar("T", bound="FinalizeBuildRequestRequest")


@_attrs_define
class FinalizeBuildRequestRequest:
    """CI builds ``checksums.json`` (schema 2) itself and sends only its digest; LokSTEP signs a statement naming it.

    Attributes:
        algorithm (AlgorithmEnum): * `sha256` - sha256
        checksum_manifest_sha256 (str): SHA-256 of the exact checksums.json bytes written into the image.
        file_count (int): Number of entries in checksums.json's files. At least 1 when integrity is required.
        runtime_manifest_sha256 (str): SHA-256 of the exact runtime-manifest.json bytes in the image.
    """

    algorithm: AlgorithmEnum
    checksum_manifest_sha256: str
    file_count: int
    runtime_manifest_sha256: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        algorithm: str = self.algorithm

        checksum_manifest_sha256 = self.checksum_manifest_sha256

        file_count = self.file_count

        runtime_manifest_sha256 = self.runtime_manifest_sha256

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "algorithm": algorithm,
                "checksum_manifest_sha256": checksum_manifest_sha256,
                "file_count": file_count,
                "runtime_manifest_sha256": runtime_manifest_sha256,
            }
        )

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("algorithm", (None, str(self.algorithm).encode(), "text/plain")))

        files.append(
            (
                "checksum_manifest_sha256",
                (None, str(self.checksum_manifest_sha256).encode(), "text/plain"),
            )
        )

        files.append(("file_count", (None, str(self.file_count).encode(), "text/plain")))

        files.append(
            (
                "runtime_manifest_sha256",
                (None, str(self.runtime_manifest_sha256).encode(), "text/plain"),
            )
        )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        algorithm = check_algorithm_enum(d.pop("algorithm"))

        checksum_manifest_sha256 = d.pop("checksum_manifest_sha256")

        file_count = d.pop("file_count")

        runtime_manifest_sha256 = d.pop("runtime_manifest_sha256")

        finalize_build_request_request = cls(
            algorithm=algorithm,
            checksum_manifest_sha256=checksum_manifest_sha256,
            file_count=file_count,
            runtime_manifest_sha256=runtime_manifest_sha256,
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
