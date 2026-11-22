from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.status_0d0_enum import check_status_0d0_enum
from ..models.status_0d0_enum import Status0D0Enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="OrganizationSubscriptionRequest")


@_attrs_define
class OrganizationSubscriptionRequest:
    """
    Attributes:
        organization (UUID):
        plan (UUID):
        current_period_start (datetime.datetime):
        current_period_end (datetime.datetime):
        status (Status0D0Enum | Unset): * `active` - Active
            * `trialing` - Trialing
            * `past_due` - Past Due
            * `cancelled` - Cancelled
        cancel_at_period_end (bool | Unset):
        stripe_subscription_id (str | Unset):
    """

    organization: UUID
    plan: UUID
    current_period_start: datetime.datetime
    current_period_end: datetime.datetime
    status: Status0D0Enum | Unset = UNSET
    cancel_at_period_end: bool | Unset = UNSET
    stripe_subscription_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organization = str(self.organization)

        plan = str(self.plan)

        current_period_start = self.current_period_start.isoformat()

        current_period_end = self.current_period_end.isoformat()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        cancel_at_period_end = self.cancel_at_period_end

        stripe_subscription_id = self.stripe_subscription_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "organization": organization,
                "plan": plan,
                "current_period_start": current_period_start,
                "current_period_end": current_period_end,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if cancel_at_period_end is not UNSET:
            field_dict["cancel_at_period_end"] = cancel_at_period_end
        if stripe_subscription_id is not UNSET:
            field_dict["stripe_subscription_id"] = stripe_subscription_id

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("organization", (None, str(self.organization), "text/plain")))

        files.append(("plan", (None, str(self.plan), "text/plain")))

        files.append(
            (
                "current_period_start",
                (None, self.current_period_start.isoformat().encode(), "text/plain"),
            )
        )

        files.append(
            (
                "current_period_end",
                (None, self.current_period_end.isoformat().encode(), "text/plain"),
            )
        )

        if not isinstance(self.status, Unset):
            files.append(("status", (None, str(self.status).encode(), "text/plain")))

        if not isinstance(self.cancel_at_period_end, Unset):
            files.append(
                (
                    "cancel_at_period_end",
                    (None, str(self.cancel_at_period_end).encode(), "text/plain"),
                )
            )

        if not isinstance(self.stripe_subscription_id, Unset):
            files.append(
                (
                    "stripe_subscription_id",
                    (None, str(self.stripe_subscription_id).encode(), "text/plain"),
                )
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        organization = UUID(d.pop("organization"))

        plan = UUID(d.pop("plan"))

        current_period_start = datetime.datetime.fromisoformat(d.pop("current_period_start"))

        current_period_end = datetime.datetime.fromisoformat(d.pop("current_period_end"))

        _status = d.pop("status", UNSET)
        status: Status0D0Enum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_status_0d0_enum(_status)

        cancel_at_period_end = d.pop("cancel_at_period_end", UNSET)

        stripe_subscription_id = d.pop("stripe_subscription_id", UNSET)

        organization_subscription_request = cls(
            organization=organization,
            plan=plan,
            current_period_start=current_period_start,
            current_period_end=current_period_end,
            status=status,
            cancel_at_period_end=cancel_at_period_end,
            stripe_subscription_id=stripe_subscription_id,
        )

        organization_subscription_request.additional_properties = d
        return organization_subscription_request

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
