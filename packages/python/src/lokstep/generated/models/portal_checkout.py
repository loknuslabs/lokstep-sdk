from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.portal_checkout_status_enum import (
    PortalCheckoutStatusEnum,
    check_portal_checkout_status_enum,
)

T = TypeVar("T", bound="PortalCheckout")


@_attrs_define
class PortalCheckout:
    """
    Attributes:
        id (UUID):
        status (PortalCheckoutStatusEnum): * `open` - Waiting for the payment
            * `paid` - Paid
            * `refunded` - Paid and refunded
            * `expired` - Ended without a payment
        created_at (datetime.datetime):
    """

    id: UUID
    status: PortalCheckoutStatusEnum
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status: str = self.status

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = check_portal_checkout_status_enum(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        portal_checkout = cls(
            id=id,
            status=status,
            created_at=created_at,
        )

        portal_checkout.additional_properties = d
        return portal_checkout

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
