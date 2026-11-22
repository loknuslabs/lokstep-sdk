from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.refund_status_enum import check_refund_status_enum
from ..models.refund_status_enum import RefundStatusEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID


T = TypeVar("T", bound="PatchedRefundRequest")


@_attrs_define
class PatchedRefundRequest:
    """
    Attributes:
        payment (UUID | Unset):
        stripe_refund_id (str | Unset):
        amount (str | Unset):
        currency (str | Unset):
        status (RefundStatusEnum | Unset): * `pending` - Pending
            * `succeeded` - Succeeded
            * `failed` - Failed
            * `cancelled` - Cancelled
        reason (str | Unset):
        processed_by (int | None | Unset):
    """

    payment: UUID | Unset = UNSET
    stripe_refund_id: str | Unset = UNSET
    amount: str | Unset = UNSET
    currency: str | Unset = UNSET
    status: RefundStatusEnum | Unset = UNSET
    reason: str | Unset = UNSET
    processed_by: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payment: str | Unset = UNSET
        if not isinstance(self.payment, Unset):
            payment = str(self.payment)

        stripe_refund_id = self.stripe_refund_id

        amount = self.amount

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
        field_dict.update({})
        if payment is not UNSET:
            field_dict["payment"] = payment
        if stripe_refund_id is not UNSET:
            field_dict["stripe_refund_id"] = stripe_refund_id
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if status is not UNSET:
            field_dict["status"] = status
        if reason is not UNSET:
            field_dict["reason"] = reason
        if processed_by is not UNSET:
            field_dict["processed_by"] = processed_by

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.payment, Unset):
            files.append(("payment", (None, str(self.payment), "text/plain")))

        if not isinstance(self.stripe_refund_id, Unset):
            files.append(
                ("stripe_refund_id", (None, str(self.stripe_refund_id).encode(), "text/plain"))
            )

        if not isinstance(self.amount, Unset):
            files.append(("amount", (None, str(self.amount).encode(), "text/plain")))

        if not isinstance(self.currency, Unset):
            files.append(("currency", (None, str(self.currency).encode(), "text/plain")))

        if not isinstance(self.status, Unset):
            files.append(("status", (None, str(self.status).encode(), "text/plain")))

        if not isinstance(self.reason, Unset):
            files.append(("reason", (None, str(self.reason).encode(), "text/plain")))

        if not isinstance(self.processed_by, Unset):
            if isinstance(self.processed_by, int):
                files.append(
                    ("processed_by", (None, str(self.processed_by).encode(), "text/plain"))
                )
            else:
                files.append(
                    ("processed_by", (None, str(self.processed_by).encode(), "text/plain"))
                )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _payment = d.pop("payment", UNSET)
        payment: UUID | Unset
        if isinstance(_payment, Unset):
            payment = UNSET
        else:
            payment = UUID(_payment)

        stripe_refund_id = d.pop("stripe_refund_id", UNSET)

        amount = d.pop("amount", UNSET)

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

        patched_refund_request = cls(
            payment=payment,
            stripe_refund_id=stripe_refund_id,
            amount=amount,
            currency=currency,
            status=status,
            reason=reason,
            processed_by=processed_by,
        )

        patched_refund_request.additional_properties = d
        return patched_refund_request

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
