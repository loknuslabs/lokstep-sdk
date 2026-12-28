from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.blank_enum import BlankEnum, check_blank_enum
from ..models.cannot_buy_reason_enum import CannotBuyReasonEnum, check_cannot_buy_reason_enum

if TYPE_CHECKING:
    from ..models.portal_product import PortalProduct


T = TypeVar("T", bound="PortalShop")


@_attrs_define
class PortalShop:
    """
    Attributes:
        products (list[PortalProduct]):
        can_buy (bool):
        reason (BlankEnum | CannotBuyReasonEnum): Why the caller can't buy. Blank when they can.

            * `not_for_sale` - The app doesn't sell licenses at the moment.
            * `has_license` - You already have a license for this app.
            * `license_disabled` - Your license was disabled. Contact support.
            * `not_a_customer` - This app doesn't sell licenses to everyone yet.
            * `confirming` - Your last payment is being confirmed. Wait a moment, then look at your payments.
    """

    products: list[PortalProduct]
    can_buy: bool
    reason: BlankEnum | CannotBuyReasonEnum
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)

        can_buy = self.can_buy

        reason: str
        if isinstance(self.reason, str):
            reason = self.reason
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "products": products,
                "can_buy": can_buy,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.portal_product import PortalProduct  # noqa: PLC0415

        d = dict(src_dict)
        products = []
        _products = d.pop("products")
        for products_item_data in _products:
            products_item = PortalProduct.from_dict(products_item_data)

            products.append(products_item)

        can_buy = d.pop("can_buy")

        def _parse_reason(data: object) -> BlankEnum | CannotBuyReasonEnum:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_0 = check_cannot_buy_reason_enum(data)

                return reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, str):
                raise TypeError()
            reason_type_1 = check_blank_enum(data)

            return reason_type_1

        reason = _parse_reason(d.pop("reason"))

        portal_shop = cls(
            products=products,
            can_buy=can_buy,
            reason=reason,
        )

        portal_shop.additional_properties = d
        return portal_shop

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
