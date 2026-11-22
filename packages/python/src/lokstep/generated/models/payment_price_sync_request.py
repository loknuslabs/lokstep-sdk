from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID


T = TypeVar("T", bound="PaymentPriceSyncRequest")


@_attrs_define
class PaymentPriceSyncRequest:
    """
    Attributes:
        app (UUID):
        stripe_price_id (str | Unset):
    """

    app: UUID
    stripe_price_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app = str(self.app)

        stripe_price_id = self.stripe_price_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app": app,
            }
        )
        if stripe_price_id is not UNSET:
            field_dict["stripe_price_id"] = stripe_price_id

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.stripe_price_id, Unset):
            files.append(
                ("stripe_price_id", (None, str(self.stripe_price_id).encode(), "text/plain"))
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app = UUID(d.pop("app"))

        stripe_price_id = d.pop("stripe_price_id", UNSET)

        payment_price_sync_request = cls(
            app=app,
            stripe_price_id=stripe_price_id,
        )

        payment_price_sync_request.additional_properties = d
        return payment_price_sync_request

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
