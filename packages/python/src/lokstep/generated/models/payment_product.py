from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.payment_price import PaymentPrice


T = TypeVar("T", bound="PaymentProduct")


@_attrs_define
class PaymentProduct:
    """
    Attributes:
        id (UUID):
        organization (UUID):
        app (UUID):
        stripe_account (UUID):
        stripe_product_id (str):
        name (str):
        prices (list[PaymentPrice]):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        description (str | Unset):
        is_active (bool | Unset):
    """

    id: UUID
    organization: UUID
    app: UUID
    stripe_account: UUID
    stripe_product_id: str
    name: str
    prices: list[PaymentPrice]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    description: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.payment_price import PaymentPrice  # noqa: PLC0415

        id = str(self.id)

        organization = str(self.organization)

        app = str(self.app)

        stripe_account = str(self.stripe_account)

        stripe_product_id = self.stripe_product_id

        name = self.name

        prices = []
        for prices_item_data in self.prices:
            prices_item = prices_item_data.to_dict()
            prices.append(prices_item)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        description = self.description

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization": organization,
                "app": app,
                "stripe_account": stripe_account,
                "stripe_product_id": stripe_product_id,
                "name": name,
                "prices": prices,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.payment_price import PaymentPrice  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        organization = UUID(d.pop("organization"))

        app = UUID(d.pop("app"))

        stripe_account = UUID(d.pop("stripe_account"))

        stripe_product_id = d.pop("stripe_product_id")

        name = d.pop("name")

        prices = []
        _prices = d.pop("prices")
        for prices_item_data in _prices:
            prices_item = PaymentPrice.from_dict(prices_item_data)

            prices.append(prices_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        description = d.pop("description", UNSET)

        is_active = d.pop("is_active", UNSET)

        payment_product = cls(
            id=id,
            organization=organization,
            app=app,
            stripe_account=stripe_account,
            stripe_product_id=stripe_product_id,
            name=name,
            prices=prices,
            created_at=created_at,
            updated_at=updated_at,
            description=description,
            is_active=is_active,
        )

        payment_product.additional_properties = d
        return payment_product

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
