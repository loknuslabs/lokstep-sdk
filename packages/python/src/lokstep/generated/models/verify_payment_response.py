from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.verify_payment_response_license_type_0 import VerifyPaymentResponseLicenseType0
    from ..models.verify_payment_response_payment import VerifyPaymentResponsePayment


T = TypeVar("T", bound="VerifyPaymentResponse")


@_attrs_define
class VerifyPaymentResponse:
    """
    Attributes:
        payment (VerifyPaymentResponsePayment):
        message (str):
        license_ (None | Unset | VerifyPaymentResponseLicenseType0):
    """

    payment: VerifyPaymentResponsePayment
    message: str
    license_: None | Unset | VerifyPaymentResponseLicenseType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.verify_payment_response_license_type_0 import (
            VerifyPaymentResponseLicenseType0,
        )  # noqa: PLC0415
        from ..models.verify_payment_response_payment import VerifyPaymentResponsePayment  # noqa: PLC0415

        payment = self.payment.to_dict()

        message = self.message

        license_: dict[str, Any] | None | Unset
        if isinstance(self.license_, Unset):
            license_ = UNSET
        elif isinstance(self.license_, VerifyPaymentResponseLicenseType0):
            license_ = self.license_.to_dict()
        else:
            license_ = self.license_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "payment": payment,
                "message": message,
            }
        )
        if license_ is not UNSET:
            field_dict["license"] = license_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verify_payment_response_license_type_0 import (
            VerifyPaymentResponseLicenseType0,
        )  # noqa: PLC0415
        from ..models.verify_payment_response_payment import VerifyPaymentResponsePayment  # noqa: PLC0415

        d = dict(src_dict)
        payment = VerifyPaymentResponsePayment.from_dict(d.pop("payment"))

        message = d.pop("message")

        def _parse_license_(data: object) -> None | Unset | VerifyPaymentResponseLicenseType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                license_type_0 = VerifyPaymentResponseLicenseType0.from_dict(data)

                return license_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VerifyPaymentResponseLicenseType0, data)

        license_ = _parse_license_(d.pop("license", UNSET))

        verify_payment_response = cls(
            payment=payment,
            message=message,
            license_=license_,
        )

        verify_payment_response.additional_properties = d
        return verify_payment_response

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
