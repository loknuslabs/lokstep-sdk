from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.status_0d0_enum import check_status_0d0_enum
from ..models.status_0d0_enum import Status0D0Enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="AppSubscription")


@_attrs_define
class AppSubscription:
    """
    Attributes:
        id (UUID):
        app (UUID):
        organization (UUID):
        plan (UUID):
        current_period_start (datetime.datetime):
        current_period_end (datetime.datetime):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        status (Status0D0Enum | Unset): * `active` - Active
            * `trialing` - Trialing
            * `past_due` - Past Due
            * `cancelled` - Cancelled
        cancel_at_period_end (bool | Unset):
        stripe_subscription_id (str | Unset):
    """

    id: UUID
    app: UUID
    organization: UUID
    plan: UUID
    current_period_start: datetime.datetime
    current_period_end: datetime.datetime
    created_at: datetime.datetime
    updated_at: datetime.datetime
    status: Status0D0Enum | Unset = UNSET
    cancel_at_period_end: bool | Unset = UNSET
    stripe_subscription_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        organization = str(self.organization)

        plan = str(self.plan)

        current_period_start = self.current_period_start.isoformat()

        current_period_end = self.current_period_end.isoformat()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        cancel_at_period_end = self.cancel_at_period_end

        stripe_subscription_id = self.stripe_subscription_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "organization": organization,
                "plan": plan,
                "current_period_start": current_period_start,
                "current_period_end": current_period_end,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if cancel_at_period_end is not UNSET:
            field_dict["cancel_at_period_end"] = cancel_at_period_end
        if stripe_subscription_id is not UNSET:
            field_dict["stripe_subscription_id"] = stripe_subscription_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        organization = UUID(d.pop("organization"))

        plan = UUID(d.pop("plan"))

        current_period_start = datetime.datetime.fromisoformat(d.pop("current_period_start"))

        current_period_end = datetime.datetime.fromisoformat(d.pop("current_period_end"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _status = d.pop("status", UNSET)
        status: Status0D0Enum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_status_0d0_enum(_status)

        cancel_at_period_end = d.pop("cancel_at_period_end", UNSET)

        stripe_subscription_id = d.pop("stripe_subscription_id", UNSET)

        app_subscription = cls(
            id=id,
            app=app,
            organization=organization,
            plan=plan,
            current_period_start=current_period_start,
            current_period_end=current_period_end,
            created_at=created_at,
            updated_at=updated_at,
            status=status,
            cancel_at_period_end=cancel_at_period_end,
            stripe_subscription_id=stripe_subscription_id,
        )

        app_subscription.additional_properties = d
        return app_subscription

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
