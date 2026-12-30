from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.payment_status_enum import PaymentStatusEnum, check_payment_status_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedPaymentRequest")


@_attrs_define
class PatchedPaymentRequest:
    """
    Attributes:
        app (UUID | Unset):
        user (int | None | Unset):
        payer_email (str | Unset):
        stripe_payment_id (str | Unset):
        amount (str | Unset):
        currency (str | Unset):
        payment_status (PaymentStatusEnum | Unset): * `pending` - Pending
            * `processing` - Processing
            * `completed` - Completed
            * `failed` - Failed
            * `canceled` - Canceled
            * `partially_refunded` - Partially refunded
            * `refunded` - Refunded
    """

    app: UUID | Unset = UNSET
    user: int | None | Unset = UNSET
    payer_email: str | Unset = UNSET
    stripe_payment_id: str | Unset = UNSET
    amount: str | Unset = UNSET
    currency: str | Unset = UNSET
    payment_status: PaymentStatusEnum | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        user: int | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        payer_email = self.payer_email

        stripe_payment_id = self.stripe_payment_id

        amount = self.amount

        currency = self.currency

        payment_status: str | Unset = UNSET
        if not isinstance(self.payment_status, Unset):
            payment_status = self.payment_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if user is not UNSET:
            field_dict["user"] = user
        if payer_email is not UNSET:
            field_dict["payer_email"] = payer_email
        if stripe_payment_id is not UNSET:
            field_dict["stripe_payment_id"] = stripe_payment_id
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if payment_status is not UNSET:
            field_dict["payment_status"] = payment_status

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.user, Unset):
            if isinstance(self.user, int):
                files.append(("user", (None, str(self.user).encode(), "text/plain")))
            else:
                files.append(("user", (None, str(self.user).encode(), "text/plain")))

        if not isinstance(self.payer_email, Unset):
            files.append(("payer_email", (None, str(self.payer_email).encode(), "text/plain")))

        if not isinstance(self.stripe_payment_id, Unset):
            files.append(
                ("stripe_payment_id", (None, str(self.stripe_payment_id).encode(), "text/plain"))
            )

        if not isinstance(self.amount, Unset):
            files.append(("amount", (None, str(self.amount).encode(), "text/plain")))

        if not isinstance(self.currency, Unset):
            files.append(("currency", (None, str(self.currency).encode(), "text/plain")))

        if not isinstance(self.payment_status, Unset):
            files.append(
                ("payment_status", (None, str(self.payment_status).encode(), "text/plain"))
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _app = d.pop("app", UNSET)
        app: UUID | Unset
        if isinstance(_app, Unset):
            app = UNSET
        else:
            app = UUID(_app)

        def _parse_user(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        payer_email = d.pop("payer_email", UNSET)

        stripe_payment_id = d.pop("stripe_payment_id", UNSET)

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        _payment_status = d.pop("payment_status", UNSET)
        payment_status: PaymentStatusEnum | Unset
        if isinstance(_payment_status, Unset):
            payment_status = UNSET
        else:
            payment_status = check_payment_status_enum(_payment_status)

        patched_payment_request = cls(
            app=app,
            user=user,
            payer_email=payer_email,
            stripe_payment_id=stripe_payment_id,
            amount=amount,
            currency=currency,
            payment_status=payment_status,
        )

        patched_payment_request.additional_properties = d
        return patched_payment_request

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
