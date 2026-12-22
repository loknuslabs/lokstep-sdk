from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.prepare_build_response_runtime_manifest import PrepareBuildResponseRuntimeManifest
    from ..models.signature_envelope import SignatureEnvelope


T = TypeVar("T", bound="PrepareBuildResponse")


@_attrs_define
class PrepareBuildResponse:
    """
    Attributes:
        build_id (UUID):
        runtime_manifest (PrepareBuildResponseRuntimeManifest): Write canonicalize(runtime_manifest) as runtime-
            manifest.json.
        runtime_manifest_sig (SignatureEnvelope): The ``.sig`` file content: signature by the app key, plus the app key
            certificate signed by the root.
        runtime_manifest_sha256 (str): SHA-256 of the canonical runtime manifest bytes.
    """

    build_id: UUID
    runtime_manifest: PrepareBuildResponseRuntimeManifest
    runtime_manifest_sig: SignatureEnvelope
    runtime_manifest_sha256: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build_id = str(self.build_id)

        runtime_manifest = self.runtime_manifest.to_dict()

        runtime_manifest_sig = self.runtime_manifest_sig.to_dict()

        runtime_manifest_sha256 = self.runtime_manifest_sha256

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "build_id": build_id,
                "runtime_manifest": runtime_manifest,
                "runtime_manifest_sig": runtime_manifest_sig,
                "runtime_manifest_sha256": runtime_manifest_sha256,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prepare_build_response_runtime_manifest import (
            PrepareBuildResponseRuntimeManifest,  # noqa: PLC0415
        )
        from ..models.signature_envelope import SignatureEnvelope  # noqa: PLC0415

        d = dict(src_dict)
        build_id = UUID(d.pop("build_id"))

        runtime_manifest = PrepareBuildResponseRuntimeManifest.from_dict(d.pop("runtime_manifest"))

        runtime_manifest_sig = SignatureEnvelope.from_dict(d.pop("runtime_manifest_sig"))

        runtime_manifest_sha256 = d.pop("runtime_manifest_sha256")

        prepare_build_response = cls(
            build_id=build_id,
            runtime_manifest=runtime_manifest,
            runtime_manifest_sig=runtime_manifest_sig,
            runtime_manifest_sha256=runtime_manifest_sha256,
        )

        prepare_build_response.additional_properties = d
        return prepare_build_response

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
