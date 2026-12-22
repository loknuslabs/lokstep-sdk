from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runtime_license_envelope_certificate import RuntimeLicenseEnvelopeCertificate
    from ..models.runtime_license_payload import RuntimeLicensePayload


T = TypeVar("T", bound="RuntimeLicenseEnvelope")


@_attrs_define
class RuntimeLicenseEnvelope:
    """Documentation only. The unsigned ``LICENSE_INVALID`` answer carries ``payload`` alone (see the service).

    Attributes:
        payload (RuntimeLicensePayload): Documentation only: the signed payload. Failures carry ``error`` instead of the
            last two fields.
        schema_version (int | Unset):
        kid (str | Unset):
        alg (str | Unset):
        signature (str | Unset):
        certificate (RuntimeLicenseEnvelopeCertificate | Unset):
        certificate_signature (str | Unset):
    """

    payload: RuntimeLicensePayload
    schema_version: int | Unset = UNSET
    kid: str | Unset = UNSET
    alg: str | Unset = UNSET
    signature: str | Unset = UNSET
    certificate: RuntimeLicenseEnvelopeCertificate | Unset = UNSET
    certificate_signature: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payload = self.payload.to_dict()

        schema_version = self.schema_version

        kid = self.kid

        alg = self.alg

        signature = self.signature

        certificate: dict[str, Any] | Unset = UNSET
        if not isinstance(self.certificate, Unset):
            certificate = self.certificate.to_dict()

        certificate_signature = self.certificate_signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "payload": payload,
            }
        )
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if kid is not UNSET:
            field_dict["kid"] = kid
        if alg is not UNSET:
            field_dict["alg"] = alg
        if signature is not UNSET:
            field_dict["signature"] = signature
        if certificate is not UNSET:
            field_dict["certificate"] = certificate
        if certificate_signature is not UNSET:
            field_dict["certificate_signature"] = certificate_signature

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_license_envelope_certificate import RuntimeLicenseEnvelopeCertificate  # noqa: PLC0415
        from ..models.runtime_license_payload import RuntimeLicensePayload  # noqa: PLC0415

        d = dict(src_dict)
        payload = RuntimeLicensePayload.from_dict(d.pop("payload"))

        schema_version = d.pop("schema_version", UNSET)

        kid = d.pop("kid", UNSET)

        alg = d.pop("alg", UNSET)

        signature = d.pop("signature", UNSET)

        _certificate = d.pop("certificate", UNSET)
        certificate: RuntimeLicenseEnvelopeCertificate | Unset
        if isinstance(_certificate, Unset):
            certificate = UNSET
        else:
            certificate = RuntimeLicenseEnvelopeCertificate.from_dict(_certificate)

        certificate_signature = d.pop("certificate_signature", UNSET)

        runtime_license_envelope = cls(
            payload=payload,
            schema_version=schema_version,
            kid=kid,
            alg=alg,
            signature=signature,
            certificate=certificate,
            certificate_signature=certificate_signature,
        )

        runtime_license_envelope.additional_properties = d
        return runtime_license_envelope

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
