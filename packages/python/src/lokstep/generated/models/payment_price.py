from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.billing_interval_enum import BillingIntervalEnum
from ..models.billing_interval_enum import check_billing_interval_enum
from ..models.billing_type_enum import BillingTypeEnum
from ..models.billing_type_enum import check_billing_type_enum
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="PaymentPrice")


@_attrs_define
class PaymentPrice:
    """
    Attributes:
        id (UUID):
        product (UUID):
        stripe_price_id (str):
        currency (str):
        unit_amount (int): Amount in the currency's minor unit.
        billing_type (BillingTypeEnum): * `one_time` - One-time
            * `recurring` - Recurring
        billing_interval (BillingIntervalEnum): * `day` - Daily
            * `week` - Weekly
            * `month` - Monthly
            * `year` - Yearly
        is_active (bool):
        fulfills_license (bool): When set, the license checkout uses this one-time price.
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
    """

    id: UUID
    product: UUID
    stripe_price_id: str
    currency: str
    unit_amount: int
    billing_type: BillingTypeEnum
    billing_interval: BillingIntervalEnum
    is_active: bool
    fulfills_license: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        product = str(self.product)

        stripe_price_id = self.stripe_price_id

        currency = self.currency

        unit_amount = self.unit_amount

        billing_type: str = self.billing_type

        billing_interval: str = self.billing_interval

        is_active = self.is_active

        fulfills_license = self.fulfills_license

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "product": product,
                "stripe_price_id": stripe_price_id,
                "currency": currency,
                "unit_amount": unit_amount,
                "billing_type": billing_type,
                "billing_interval": billing_interval,
                "is_active": is_active,
                "fulfills_license": fulfills_license,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        product = UUID(d.pop("product"))

        stripe_price_id = d.pop("stripe_price_id")

        currency = d.pop("currency")

        unit_amount = d.pop("unit_amount")

        billing_type = check_billing_type_enum(d.pop("billing_type"))

        billing_interval = check_billing_interval_enum(d.pop("billing_interval"))

        is_active = d.pop("is_active")

        fulfills_license = d.pop("fulfills_license")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        payment_price = cls(
            id=id,
            product=product,
            stripe_price_id=stripe_price_id,
            currency=currency,
            unit_amount=unit_amount,
            billing_type=billing_type,
            billing_interval=billing_interval,
            is_active=is_active,
            fulfills_license=fulfills_license,
            created_at=created_at,
            updated_at=updated_at,
        )

        payment_price.additional_properties = d
        return payment_price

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
