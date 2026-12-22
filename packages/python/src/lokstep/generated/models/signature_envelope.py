from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.signature_envelope_certificate import SignatureEnvelopeCertificate


T = TypeVar("T", bound="SignatureEnvelope")


@_attrs_define
class SignatureEnvelope:
    """The ``.sig`` file content: signature by the app key, plus the app key certificate signed by the root.

    Attributes:
        schema_version (int):
        kid (str):
        alg (str):
        signature (str):
        certificate (SignatureEnvelopeCertificate):
        certificate_signature (str):
    """

    schema_version: int
    kid: str
    alg: str
    signature: str
    certificate: SignatureEnvelopeCertificate
    certificate_signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schema_version = self.schema_version

        kid = self.kid

        alg = self.alg

        signature = self.signature

        certificate = self.certificate.to_dict()

        certificate_signature = self.certificate_signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "schema_version": schema_version,
                "kid": kid,
                "alg": alg,
                "signature": signature,
                "certificate": certificate,
                "certificate_signature": certificate_signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.signature_envelope_certificate import SignatureEnvelopeCertificate  # noqa: PLC0415

        d = dict(src_dict)
        schema_version = d.pop("schema_version")

        kid = d.pop("kid")

        alg = d.pop("alg")

        signature = d.pop("signature")

        certificate = SignatureEnvelopeCertificate.from_dict(d.pop("certificate"))

        certificate_signature = d.pop("certificate_signature")

        signature_envelope = cls(
            schema_version=schema_version,
            kid=kid,
            alg=alg,
            signature=signature,
            certificate=certificate,
            certificate_signature=certificate_signature,
        )

        signature_envelope.additional_properties = d
        return signature_envelope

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
