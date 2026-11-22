from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.refund_status_enum import check_refund_status_enum
from ..models.refund_status_enum import RefundStatusEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="Refund")


@_attrs_define
class Refund:
    """
    Attributes:
        id (UUID):
        payment (UUID):
        stripe_refund_id (str):
        amount (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        currency (str | Unset):
        status (RefundStatusEnum | Unset): * `pending` - Pending
            * `succeeded` - Succeeded
            * `failed` - Failed
            * `cancelled` - Cancelled
        reason (str | Unset):
        processed_by (int | None | Unset):
    """

    id: UUID
    payment: UUID
    stripe_refund_id: str
    amount: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    currency: str | Unset = UNSET
    status: RefundStatusEnum | Unset = UNSET
    reason: str | Unset = UNSET
    processed_by: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        payment = str(self.payment)

        stripe_refund_id = self.stripe_refund_id

        amount = self.amount

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        currency = self.currency

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        reason = self.reason

        processed_by: int | None | Unset
        if isinstance(self.processed_by, Unset):
            processed_by = UNSET
        else:
            processed_by = self.processed_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "payment": payment,
                "stripe_refund_id": stripe_refund_id,
                "amount": amount,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if status is not UNSET:
            field_dict["status"] = status
        if reason is not UNSET:
            field_dict["reason"] = reason
        if processed_by is not UNSET:
            field_dict["processed_by"] = processed_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        payment = UUID(d.pop("payment"))

        stripe_refund_id = d.pop("stripe_refund_id")

        amount = d.pop("amount")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        currency = d.pop("currency", UNSET)

        _status = d.pop("status", UNSET)
        status: RefundStatusEnum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_refund_status_enum(_status)

        reason = d.pop("reason", UNSET)

        def _parse_processed_by(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        processed_by = _parse_processed_by(d.pop("processed_by", UNSET))

        refund = cls(
            id=id,
            payment=payment,
            stripe_refund_id=stripe_refund_id,
            amount=amount,
            created_at=created_at,
            updated_at=updated_at,
            currency=currency,
            status=status,
            reason=reason,
            processed_by=processed_by,
        )

        refund.additional_properties = d
        return refund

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
