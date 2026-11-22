from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.account_type_enum import AccountTypeEnum
from ..models.account_type_enum import check_account_type_enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID


T = TypeVar("T", bound="StripeAccountConnectRequest")


@_attrs_define
class StripeAccountConnectRequest:
    """Internal serializer for persisting OAuth tokens after Connect callback.
    Tokens are write-only and never returned in API responses.

        Attributes:
            organization (UUID):
            stripe_account_id (str):
            account_type (AccountTypeEnum | Unset): * `standard` - Standard
                * `express` - Express
                * `custom` - Custom
            access_token (str | Unset):
            refresh_token (str | Unset):
            token_type (str | Unset):
            scope (str | Unset):
            stripe_publishable_key (str | Unset):
            livemode (bool | Unset):
            charges_enabled (bool | Unset):
            payouts_enabled (bool | Unset):
            details_submitted (bool | Unset):
            is_active (bool | Unset):
    """

    organization: UUID
    stripe_account_id: str
    account_type: AccountTypeEnum | Unset = UNSET
    access_token: str | Unset = UNSET
    refresh_token: str | Unset = UNSET
    token_type: str | Unset = UNSET
    scope: str | Unset = UNSET
    stripe_publishable_key: str | Unset = UNSET
    livemode: bool | Unset = UNSET
    charges_enabled: bool | Unset = UNSET
    payouts_enabled: bool | Unset = UNSET
    details_submitted: bool | Unset = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organization = str(self.organization)

        stripe_account_id = self.stripe_account_id

        account_type: str | Unset = UNSET
        if not isinstance(self.account_type, Unset):
            account_type = self.account_type

        access_token = self.access_token

        refresh_token = self.refresh_token

        token_type = self.token_type

        scope = self.scope

        stripe_publishable_key = self.stripe_publishable_key

        livemode = self.livemode

        charges_enabled = self.charges_enabled

        payouts_enabled = self.payouts_enabled

        details_submitted = self.details_submitted

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "organization": organization,
                "stripe_account_id": stripe_account_id,
            }
        )
        if account_type is not UNSET:
            field_dict["account_type"] = account_type
        if access_token is not UNSET:
            field_dict["access_token"] = access_token
        if refresh_token is not UNSET:
            field_dict["refresh_token"] = refresh_token
        if token_type is not UNSET:
            field_dict["token_type"] = token_type
        if scope is not UNSET:
            field_dict["scope"] = scope
        if stripe_publishable_key is not UNSET:
            field_dict["stripe_publishable_key"] = stripe_publishable_key
        if livemode is not UNSET:
            field_dict["livemode"] = livemode
        if charges_enabled is not UNSET:
            field_dict["charges_enabled"] = charges_enabled
        if payouts_enabled is not UNSET:
            field_dict["payouts_enabled"] = payouts_enabled
        if details_submitted is not UNSET:
            field_dict["details_submitted"] = details_submitted
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("organization", (None, str(self.organization), "text/plain")))

        files.append(
            ("stripe_account_id", (None, str(self.stripe_account_id).encode(), "text/plain"))
        )

        if not isinstance(self.account_type, Unset):
            files.append(("account_type", (None, str(self.account_type).encode(), "text/plain")))

        if not isinstance(self.access_token, Unset):
            files.append(("access_token", (None, str(self.access_token).encode(), "text/plain")))

        if not isinstance(self.refresh_token, Unset):
            files.append(("refresh_token", (None, str(self.refresh_token).encode(), "text/plain")))

        if not isinstance(self.token_type, Unset):
            files.append(("token_type", (None, str(self.token_type).encode(), "text/plain")))

        if not isinstance(self.scope, Unset):
            files.append(("scope", (None, str(self.scope).encode(), "text/plain")))

        if not isinstance(self.stripe_publishable_key, Unset):
            files.append(
                (
                    "stripe_publishable_key",
                    (None, str(self.stripe_publishable_key).encode(), "text/plain"),
                )
            )

        if not isinstance(self.livemode, Unset):
            files.append(("livemode", (None, str(self.livemode).encode(), "text/plain")))

        if not isinstance(self.charges_enabled, Unset):
            files.append(
                ("charges_enabled", (None, str(self.charges_enabled).encode(), "text/plain"))
            )

        if not isinstance(self.payouts_enabled, Unset):
            files.append(
                ("payouts_enabled", (None, str(self.payouts_enabled).encode(), "text/plain"))
            )

        if not isinstance(self.details_submitted, Unset):
            files.append(
                ("details_submitted", (None, str(self.details_submitted).encode(), "text/plain"))
            )

        if not isinstance(self.is_active, Unset):
            files.append(("is_active", (None, str(self.is_active).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        organization = UUID(d.pop("organization"))

        stripe_account_id = d.pop("stripe_account_id")

        _account_type = d.pop("account_type", UNSET)
        account_type: AccountTypeEnum | Unset
        if isinstance(_account_type, Unset):
            account_type = UNSET
        else:
            account_type = check_account_type_enum(_account_type)

        access_token = d.pop("access_token", UNSET)

        refresh_token = d.pop("refresh_token", UNSET)

        token_type = d.pop("token_type", UNSET)

        scope = d.pop("scope", UNSET)

        stripe_publishable_key = d.pop("stripe_publishable_key", UNSET)

        livemode = d.pop("livemode", UNSET)

        charges_enabled = d.pop("charges_enabled", UNSET)

        payouts_enabled = d.pop("payouts_enabled", UNSET)

        details_submitted = d.pop("details_submitted", UNSET)

        is_active = d.pop("is_active", UNSET)

        stripe_account_connect_request = cls(
            organization=organization,
            stripe_account_id=stripe_account_id,
            account_type=account_type,
            access_token=access_token,
            refresh_token=refresh_token,
            token_type=token_type,
            scope=scope,
            stripe_publishable_key=stripe_publishable_key,
            livemode=livemode,
            charges_enabled=charges_enabled,
            payouts_enabled=payouts_enabled,
            details_submitted=details_submitted,
            is_active=is_active,
        )

        stripe_account_connect_request.additional_properties = d
        return stripe_account_connect_request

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
