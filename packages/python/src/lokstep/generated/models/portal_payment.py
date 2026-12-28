from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_status_enum import PaymentStatusEnum, check_payment_status_enum

T = TypeVar("T", bound="PortalPayment")


@_attrs_define
class PortalPayment:
    """A payment as its buyer sees it, without Stripe's ids.

    Attributes:
        id (UUID):
        product_name (str): Blank when the product is unknown or was deleted.
        amount (str):
        currency (str):
        payment_status (PaymentStatusEnum): * `pending` - Pending
            * `processing` - Processing
            * `completed` - Completed
            * `failed` - Failed
            * `canceled` - Canceled
            * `partially_refunded` - Partially refunded
            * `refunded` - Refunded
        timestamp (datetime.datetime):
        refund_amount (None | str):
        refund_timestamp (datetime.datetime | None):
        is_test (bool): Made up by an administrator's own portal test. Show it as a test.
    """

    id: UUID
    product_name: str
    amount: str
    currency: str
    payment_status: PaymentStatusEnum
    timestamp: datetime.datetime
    refund_amount: None | str
    refund_timestamp: datetime.datetime | None
    is_test: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        product_name = self.product_name

        amount = self.amount

        currency = self.currency

        payment_status: str = self.payment_status

        timestamp = self.timestamp.isoformat()

        refund_amount: None | str
        refund_amount = self.refund_amount

        refund_timestamp: None | str
        if isinstance(self.refund_timestamp, datetime.datetime):
            refund_timestamp = self.refund_timestamp.isoformat()
        else:
            refund_timestamp = self.refund_timestamp

        is_test = self.is_test

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "product_name": product_name,
                "amount": amount,
                "currency": currency,
                "payment_status": payment_status,
                "timestamp": timestamp,
                "refund_amount": refund_amount,
                "refund_timestamp": refund_timestamp,
                "is_test": is_test,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        product_name = d.pop("product_name")

        amount = d.pop("amount")

        currency = d.pop("currency")

        payment_status = check_payment_status_enum(d.pop("payment_status"))

        timestamp = datetime.datetime.fromisoformat(d.pop("timestamp"))

        def _parse_refund_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        refund_amount = _parse_refund_amount(d.pop("refund_amount"))

        def _parse_refund_timestamp(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                refund_timestamp_type_0 = datetime.datetime.fromisoformat(data)

                return refund_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        refund_timestamp = _parse_refund_timestamp(d.pop("refund_timestamp"))

        is_test = d.pop("is_test")

        portal_payment = cls(
            id=id,
            product_name=product_name,
            amount=amount,
            currency=currency,
            payment_status=payment_status,
            timestamp=timestamp,
            refund_amount=refund_amount,
            refund_timestamp=refund_timestamp,
            is_test=is_test,
        )

        portal_payment.additional_properties = d
        return portal_payment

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
