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


T = TypeVar("T", bound="PatchedOrganizationSubscriptionRequest")


@_attrs_define
class PatchedOrganizationSubscriptionRequest:
    """
    Attributes:
        organization (UUID | Unset):
        plan (UUID | Unset):
        status (Status0D0Enum | Unset): * `active` - Active
            * `trialing` - Trialing
            * `past_due` - Past Due
            * `cancelled` - Cancelled
        current_period_start (datetime.datetime | Unset):
        current_period_end (datetime.datetime | Unset):
        cancel_at_period_end (bool | Unset):
        stripe_subscription_id (str | Unset):
    """

    organization: UUID | Unset = UNSET
    plan: UUID | Unset = UNSET
    status: Status0D0Enum | Unset = UNSET
    current_period_start: datetime.datetime | Unset = UNSET
    current_period_end: datetime.datetime | Unset = UNSET
    cancel_at_period_end: bool | Unset = UNSET
    stripe_subscription_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organization: str | Unset = UNSET
        if not isinstance(self.organization, Unset):
            organization = str(self.organization)

        plan: str | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = str(self.plan)

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        current_period_start: str | Unset = UNSET
        if not isinstance(self.current_period_start, Unset):
            current_period_start = self.current_period_start.isoformat()

        current_period_end: str | Unset = UNSET
        if not isinstance(self.current_period_end, Unset):
            current_period_end = self.current_period_end.isoformat()

        cancel_at_period_end = self.cancel_at_period_end

        stripe_subscription_id = self.stripe_subscription_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if organization is not UNSET:
            field_dict["organization"] = organization
        if plan is not UNSET:
            field_dict["plan"] = plan
        if status is not UNSET:
            field_dict["status"] = status
        if current_period_start is not UNSET:
            field_dict["current_period_start"] = current_period_start
        if current_period_end is not UNSET:
            field_dict["current_period_end"] = current_period_end
        if cancel_at_period_end is not UNSET:
            field_dict["cancel_at_period_end"] = cancel_at_period_end
        if stripe_subscription_id is not UNSET:
            field_dict["stripe_subscription_id"] = stripe_subscription_id

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.organization, Unset):
            files.append(("organization", (None, str(self.organization), "text/plain")))

        if not isinstance(self.plan, Unset):
            files.append(("plan", (None, str(self.plan), "text/plain")))

        if not isinstance(self.status, Unset):
            files.append(("status", (None, str(self.status).encode(), "text/plain")))

        if not isinstance(self.current_period_start, Unset):
            files.append(
                (
                    "current_period_start",
                    (None, self.current_period_start.isoformat().encode(), "text/plain"),
                )
            )

        if not isinstance(self.current_period_end, Unset):
            files.append(
                (
                    "current_period_end",
                    (None, self.current_period_end.isoformat().encode(), "text/plain"),
                )
            )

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
        _organization = d.pop("organization", UNSET)
        organization: UUID | Unset
        if isinstance(_organization, Unset):
            organization = UNSET
        else:
            organization = UUID(_organization)

        _plan = d.pop("plan", UNSET)
        plan: UUID | Unset
        if isinstance(_plan, Unset):
            plan = UNSET
        else:
            plan = UUID(_plan)

        _status = d.pop("status", UNSET)
        status: Status0D0Enum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_status_0d0_enum(_status)

        _current_period_start = d.pop("current_period_start", UNSET)
        current_period_start: datetime.datetime | Unset
        if isinstance(_current_period_start, Unset):
            current_period_start = UNSET
        else:
            current_period_start = datetime.datetime.fromisoformat(_current_period_start)

        _current_period_end = d.pop("current_period_end", UNSET)
        current_period_end: datetime.datetime | Unset
        if isinstance(_current_period_end, Unset):
            current_period_end = UNSET
        else:
            current_period_end = datetime.datetime.fromisoformat(_current_period_end)

        cancel_at_period_end = d.pop("cancel_at_period_end", UNSET)

        stripe_subscription_id = d.pop("stripe_subscription_id", UNSET)

        patched_organization_subscription_request = cls(
            organization=organization,
            plan=plan,
            status=status,
            current_period_start=current_period_start,
            current_period_end=current_period_end,
            cancel_at_period_end=cancel_at_period_end,
            stripe_subscription_id=stripe_subscription_id,
        )

        patched_organization_subscription_request.additional_properties = d
        return patched_organization_subscription_request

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
