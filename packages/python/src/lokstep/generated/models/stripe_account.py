from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.account_type_enum import AccountTypeEnum
from ..models.account_type_enum import check_account_type_enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="StripeAccount")


@_attrs_define
class StripeAccount:
    """
    Attributes:
        id (UUID):
        organization (UUID):
        stripe_account_id (str):
        stripe_publishable_key (str):
        livemode (bool):
        scope (str):
        charges_enabled (bool):
        payouts_enabled (bool):
        details_submitted (bool):
        is_connected (bool):
        connected_at (datetime.datetime):
        updated_at (datetime.datetime):
        disconnected_at (datetime.datetime | None):
        account_type (AccountTypeEnum | Unset): * `standard` - Standard
            * `express` - Express
            * `custom` - Custom
        is_active (bool | Unset):
    """

    id: UUID
    organization: UUID
    stripe_account_id: str
    stripe_publishable_key: str
    livemode: bool
    scope: str
    charges_enabled: bool
    payouts_enabled: bool
    details_submitted: bool
    is_connected: bool
    connected_at: datetime.datetime
    updated_at: datetime.datetime
    disconnected_at: datetime.datetime | None
    account_type: AccountTypeEnum | Unset = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        organization = str(self.organization)

        stripe_account_id = self.stripe_account_id

        stripe_publishable_key = self.stripe_publishable_key

        livemode = self.livemode

        scope = self.scope

        charges_enabled = self.charges_enabled

        payouts_enabled = self.payouts_enabled

        details_submitted = self.details_submitted

        is_connected = self.is_connected

        connected_at = self.connected_at.isoformat()

        updated_at = self.updated_at.isoformat()

        disconnected_at: None | str
        if isinstance(self.disconnected_at, datetime.datetime):
            disconnected_at = self.disconnected_at.isoformat()
        else:
            disconnected_at = self.disconnected_at

        account_type: str | Unset = UNSET
        if not isinstance(self.account_type, Unset):
            account_type = self.account_type

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization": organization,
                "stripe_account_id": stripe_account_id,
                "stripe_publishable_key": stripe_publishable_key,
                "livemode": livemode,
                "scope": scope,
                "charges_enabled": charges_enabled,
                "payouts_enabled": payouts_enabled,
                "details_submitted": details_submitted,
                "is_connected": is_connected,
                "connected_at": connected_at,
                "updated_at": updated_at,
                "disconnected_at": disconnected_at,
            }
        )
        if account_type is not UNSET:
            field_dict["account_type"] = account_type
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        organization = UUID(d.pop("organization"))

        stripe_account_id = d.pop("stripe_account_id")

        stripe_publishable_key = d.pop("stripe_publishable_key")

        livemode = d.pop("livemode")

        scope = d.pop("scope")

        charges_enabled = d.pop("charges_enabled")

        payouts_enabled = d.pop("payouts_enabled")

        details_submitted = d.pop("details_submitted")

        is_connected = d.pop("is_connected")

        connected_at = datetime.datetime.fromisoformat(d.pop("connected_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_disconnected_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnected_at_type_0 = datetime.datetime.fromisoformat(data)

                return disconnected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        disconnected_at = _parse_disconnected_at(d.pop("disconnected_at"))

        _account_type = d.pop("account_type", UNSET)
        account_type: AccountTypeEnum | Unset
        if isinstance(_account_type, Unset):
            account_type = UNSET
        else:
            account_type = check_account_type_enum(_account_type)

        is_active = d.pop("is_active", UNSET)

        stripe_account = cls(
            id=id,
            organization=organization,
            stripe_account_id=stripe_account_id,
            stripe_publishable_key=stripe_publishable_key,
            livemode=livemode,
            scope=scope,
            charges_enabled=charges_enabled,
            payouts_enabled=payouts_enabled,
            details_submitted=details_submitted,
            is_connected=is_connected,
            connected_at=connected_at,
            updated_at=updated_at,
            disconnected_at=disconnected_at,
            account_type=account_type,
            is_active=is_active,
        )

        stripe_account.additional_properties = d
        return stripe_account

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
