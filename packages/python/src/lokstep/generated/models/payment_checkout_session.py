from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.payment_checkout_session_status_enum import check_payment_checkout_session_status_enum
from ..models.payment_checkout_session_status_enum import PaymentCheckoutSessionStatusEnum
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="PaymentCheckoutSession")


@_attrs_define
class PaymentCheckoutSession:
    """
    Attributes:
        id (UUID):
        organization (UUID):
        app (UUID):
        stripe_account (UUID):
        product (UUID):
        price (UUID):
        session_id (str):
        stripe_customer_id (str):
        quantity (int):
        status (PaymentCheckoutSessionStatusEnum): * `open` - Open
            * `complete` - Complete
            * `expired` - Expired
        checkout_url (str):
        expires_at (datetime.datetime | None):
        completed_at (datetime.datetime | None):
        customer_email (str):
        metadata (Any):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
    """

    id: UUID
    organization: UUID
    app: UUID
    stripe_account: UUID
    product: UUID
    price: UUID
    session_id: str
    stripe_customer_id: str
    quantity: int
    status: PaymentCheckoutSessionStatusEnum
    checkout_url: str
    expires_at: datetime.datetime | None
    completed_at: datetime.datetime | None
    customer_email: str
    metadata: Any
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        organization = str(self.organization)

        app = str(self.app)

        stripe_account = str(self.stripe_account)

        product = str(self.product)

        price = str(self.price)

        session_id = self.session_id

        stripe_customer_id = self.stripe_customer_id

        quantity = self.quantity

        status: str = self.status

        checkout_url = self.checkout_url

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        customer_email = self.customer_email

        metadata = self.metadata

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization": organization,
                "app": app,
                "stripe_account": stripe_account,
                "product": product,
                "price": price,
                "session_id": session_id,
                "stripe_customer_id": stripe_customer_id,
                "quantity": quantity,
                "status": status,
                "checkout_url": checkout_url,
                "expires_at": expires_at,
                "completed_at": completed_at,
                "customer_email": customer_email,
                "metadata": metadata,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        organization = UUID(d.pop("organization"))

        app = UUID(d.pop("app"))

        stripe_account = UUID(d.pop("stripe_account"))

        product = UUID(d.pop("product"))

        price = UUID(d.pop("price"))

        session_id = d.pop("session_id")

        stripe_customer_id = d.pop("stripe_customer_id")

        quantity = d.pop("quantity")

        status = check_payment_checkout_session_status_enum(d.pop("status"))

        checkout_url = d.pop("checkout_url")

        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completed_at"))

        customer_email = d.pop("customer_email")

        metadata = d.pop("metadata")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        payment_checkout_session = cls(
            id=id,
            organization=organization,
            app=app,
            stripe_account=stripe_account,
            product=product,
            price=price,
            session_id=session_id,
            stripe_customer_id=stripe_customer_id,
            quantity=quantity,
            status=status,
            checkout_url=checkout_url,
            expires_at=expires_at,
            completed_at=completed_at,
            customer_email=customer_email,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
        )

        payment_checkout_session.additional_properties = d
        return payment_checkout_session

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
