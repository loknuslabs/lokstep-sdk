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


T = TypeVar("T", bound="PatchedStripeAccountRequest")


@_attrs_define
class PatchedStripeAccountRequest:
    """
    Attributes:
        organization (UUID | Unset):
        account_type (AccountTypeEnum | Unset): * `standard` - Standard
            * `express` - Express
            * `custom` - Custom
        is_active (bool | Unset):
    """

    organization: UUID | Unset = UNSET
    account_type: AccountTypeEnum | Unset = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organization: str | Unset = UNSET
        if not isinstance(self.organization, Unset):
            organization = str(self.organization)

        account_type: str | Unset = UNSET
        if not isinstance(self.account_type, Unset):
            account_type = self.account_type

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if organization is not UNSET:
            field_dict["organization"] = organization
        if account_type is not UNSET:
            field_dict["account_type"] = account_type
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.organization, Unset):
            files.append(("organization", (None, str(self.organization), "text/plain")))

        if not isinstance(self.account_type, Unset):
            files.append(("account_type", (None, str(self.account_type).encode(), "text/plain")))

        if not isinstance(self.is_active, Unset):
            files.append(("is_active", (None, str(self.is_active).encode(), "text/plain")))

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

        _account_type = d.pop("account_type", UNSET)
        account_type: AccountTypeEnum | Unset
        if isinstance(_account_type, Unset):
            account_type = UNSET
        else:
            account_type = check_account_type_enum(_account_type)

        is_active = d.pop("is_active", UNSET)

        patched_stripe_account_request = cls(
            organization=organization,
            account_type=account_type,
            is_active=is_active,
        )

        patched_stripe_account_request.additional_properties = d
        return patched_stripe_account_request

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
