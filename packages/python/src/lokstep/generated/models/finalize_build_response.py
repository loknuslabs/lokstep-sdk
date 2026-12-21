from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.finalize_build_response_checksum_manifest import (
        FinalizeBuildResponseChecksumManifest,
    )
    from ..models.signature_envelope import SignatureEnvelope


T = TypeVar("T", bound="FinalizeBuildResponse")


@_attrs_define
class FinalizeBuildResponse:
    """
    Attributes:
        checksum_manifest (FinalizeBuildResponseChecksumManifest): Write canonicalize(checksum_manifest) as
            checksums.json.
        checksum_manifest_sig (SignatureEnvelope): The ``.sig`` file content: signature by the app key, plus the app key
            certificate signed by the root.
        checksum_manifest_sha256 (str): SHA-256 of the canonical bytes; the build checksum.
    """

    checksum_manifest: FinalizeBuildResponseChecksumManifest
    checksum_manifest_sig: SignatureEnvelope
    checksum_manifest_sha256: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checksum_manifest = self.checksum_manifest.to_dict()

        checksum_manifest_sig = self.checksum_manifest_sig.to_dict()

        checksum_manifest_sha256 = self.checksum_manifest_sha256

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checksum_manifest": checksum_manifest,
                "checksum_manifest_sig": checksum_manifest_sig,
                "checksum_manifest_sha256": checksum_manifest_sha256,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.finalize_build_response_checksum_manifest import (
            FinalizeBuildResponseChecksumManifest,  # noqa: PLC0415
        )
        from ..models.signature_envelope import SignatureEnvelope  # noqa: PLC0415

        d = dict(src_dict)
        checksum_manifest = FinalizeBuildResponseChecksumManifest.from_dict(
            d.pop("checksum_manifest")
        )

        checksum_manifest_sig = SignatureEnvelope.from_dict(d.pop("checksum_manifest_sig"))

        checksum_manifest_sha256 = d.pop("checksum_manifest_sha256")

        finalize_build_response = cls(
            checksum_manifest=checksum_manifest,
            checksum_manifest_sig=checksum_manifest_sig,
            checksum_manifest_sha256=checksum_manifest_sha256,
        )

        finalize_build_response.additional_properties = d
        return finalize_build_response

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
