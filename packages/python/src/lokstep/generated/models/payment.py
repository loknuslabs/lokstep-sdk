from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_status_enum import PaymentStatusEnum, check_payment_status_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.refund import Refund


T = TypeVar("T", bound="Payment")


@_attrs_define
class Payment:
    """
    Attributes:
        id (UUID):
        app (UUID):
        stripe_payment_id (str):
        checkout_session (None | UUID):
        product (None | UUID):
        price (None | UUID):
        stripe_charge_id (str):
        stripe_customer_id (str):
        amount (str):
        payment_method_type (str):
        failure_reason (str):
        timestamp (datetime.datetime):
        updated_at (datetime.datetime):
        refunded (bool):
        refund_amount (None | str):
        refund_currency (None | str):
        refund_timestamp (datetime.datetime | None):
        total_refunded (str):
        refunds (list[Refund]):
        user (int | None | Unset):
        payer_email (str | Unset):
        currency (str | Unset):
        payment_status (PaymentStatusEnum | Unset): * `pending` - Pending
            * `processing` - Processing
            * `completed` - Completed
            * `failed` - Failed
            * `canceled` - Canceled
            * `partially_refunded` - Partially refunded
            * `refunded` - Refunded
    """

    id: UUID
    app: UUID
    stripe_payment_id: str
    checkout_session: None | UUID
    product: None | UUID
    price: None | UUID
    stripe_charge_id: str
    stripe_customer_id: str
    amount: str
    payment_method_type: str
    failure_reason: str
    timestamp: datetime.datetime
    updated_at: datetime.datetime
    refunded: bool
    refund_amount: None | str
    refund_currency: None | str
    refund_timestamp: datetime.datetime | None
    total_refunded: str
    refunds: list[Refund]
    user: int | None | Unset = UNSET
    payer_email: str | Unset = UNSET
    currency: str | Unset = UNSET
    payment_status: PaymentStatusEnum | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        stripe_payment_id = self.stripe_payment_id

        checkout_session: None | str
        if isinstance(self.checkout_session, UUID):
            checkout_session = str(self.checkout_session)
        else:
            checkout_session = self.checkout_session

        product: None | str
        if isinstance(self.product, UUID):
            product = str(self.product)
        else:
            product = self.product

        price: None | str
        if isinstance(self.price, UUID):
            price = str(self.price)
        else:
            price = self.price

        stripe_charge_id = self.stripe_charge_id

        stripe_customer_id = self.stripe_customer_id

        amount = self.amount

        payment_method_type = self.payment_method_type

        failure_reason = self.failure_reason

        timestamp = self.timestamp.isoformat()

        updated_at = self.updated_at.isoformat()

        refunded = self.refunded

        refund_amount: None | str
        refund_amount = self.refund_amount

        refund_currency: None | str
        refund_currency = self.refund_currency

        refund_timestamp: None | str
        if isinstance(self.refund_timestamp, datetime.datetime):
            refund_timestamp = self.refund_timestamp.isoformat()
        else:
            refund_timestamp = self.refund_timestamp

        total_refunded = self.total_refunded

        refunds = []
        for refunds_item_data in self.refunds:
            refunds_item = refunds_item_data.to_dict()
            refunds.append(refunds_item)

        user: int | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        payer_email = self.payer_email

        currency = self.currency

        payment_status: str | Unset = UNSET
        if not isinstance(self.payment_status, Unset):
            payment_status = self.payment_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "stripe_payment_id": stripe_payment_id,
                "checkout_session": checkout_session,
                "product": product,
                "price": price,
                "stripe_charge_id": stripe_charge_id,
                "stripe_customer_id": stripe_customer_id,
                "amount": amount,
                "payment_method_type": payment_method_type,
                "failure_reason": failure_reason,
                "timestamp": timestamp,
                "updated_at": updated_at,
                "refunded": refunded,
                "refund_amount": refund_amount,
                "refund_currency": refund_currency,
                "refund_timestamp": refund_timestamp,
                "total_refunded": total_refunded,
                "refunds": refunds,
            }
        )
        if user is not UNSET:
            field_dict["user"] = user
        if payer_email is not UNSET:
            field_dict["payer_email"] = payer_email
        if currency is not UNSET:
            field_dict["currency"] = currency
        if payment_status is not UNSET:
            field_dict["payment_status"] = payment_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.refund import Refund  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        stripe_payment_id = d.pop("stripe_payment_id")

        def _parse_checkout_session(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checkout_session_type_0 = UUID(data)

                return checkout_session_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        checkout_session = _parse_checkout_session(d.pop("checkout_session"))

        def _parse_product(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                product_type_0 = UUID(data)

                return product_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        product = _parse_product(d.pop("product"))

        def _parse_price(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                price_type_0 = UUID(data)

                return price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        price = _parse_price(d.pop("price"))

        stripe_charge_id = d.pop("stripe_charge_id")

        stripe_customer_id = d.pop("stripe_customer_id")

        amount = d.pop("amount")

        payment_method_type = d.pop("payment_method_type")

        failure_reason = d.pop("failure_reason")

        timestamp = datetime.datetime.fromisoformat(d.pop("timestamp"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        refunded = d.pop("refunded")

        def _parse_refund_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        refund_amount = _parse_refund_amount(d.pop("refund_amount"))

        def _parse_refund_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        refund_currency = _parse_refund_currency(d.pop("refund_currency"))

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

        total_refunded = d.pop("total_refunded")

        refunds = []
        _refunds = d.pop("refunds")
        for refunds_item_data in _refunds:
            refunds_item = Refund.from_dict(refunds_item_data)

            refunds.append(refunds_item)

        def _parse_user(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        payer_email = d.pop("payer_email", UNSET)

        currency = d.pop("currency", UNSET)

        _payment_status = d.pop("payment_status", UNSET)
        payment_status: PaymentStatusEnum | Unset
        if isinstance(_payment_status, Unset):
            payment_status = UNSET
        else:
            payment_status = check_payment_status_enum(_payment_status)

        payment = cls(
            id=id,
            app=app,
            stripe_payment_id=stripe_payment_id,
            checkout_session=checkout_session,
            product=product,
            price=price,
            stripe_charge_id=stripe_charge_id,
            stripe_customer_id=stripe_customer_id,
            amount=amount,
            payment_method_type=payment_method_type,
            failure_reason=failure_reason,
            timestamp=timestamp,
            updated_at=updated_at,
            refunded=refunded,
            refund_amount=refund_amount,
            refund_currency=refund_currency,
            refund_timestamp=refund_timestamp,
            total_refunded=total_refunded,
            refunds=refunds,
            user=user,
            payer_email=payer_email,
            currency=currency,
            payment_status=payment_status,
        )

        payment.additional_properties = d
        return payment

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
