from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceApprovalDetailsResponse")


@_attrs_define
class DeviceApprovalDetailsResponse:
    """
    Attributes:
        id (UUID):
        created_at (datetime.datetime):
        expires_at (datetime.datetime):
        requires_verification (bool): Call `auth/confirm` before approving.
        device_name (str | Unset):
        ip_address (None | str | Unset):
        user_agent (str | Unset):
    """

    id: UUID
    created_at: datetime.datetime
    expires_at: datetime.datetime
    requires_verification: bool
    device_name: str | Unset = UNSET
    ip_address: None | str | Unset = UNSET
    user_agent: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        created_at = self.created_at.isoformat()

        expires_at = self.expires_at.isoformat()

        requires_verification = self.requires_verification

        device_name = self.device_name

        ip_address: None | str | Unset
        if isinstance(self.ip_address, Unset):
            ip_address = UNSET
        else:
            ip_address = self.ip_address

        user_agent = self.user_agent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "created_at": created_at,
                "expires_at": expires_at,
                "requires_verification": requires_verification,
            }
        )
        if device_name is not UNSET:
            field_dict["device_name"] = device_name
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if user_agent is not UNSET:
            field_dict["user_agent"] = user_agent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        requires_verification = d.pop("requires_verification")

        device_name = d.pop("device_name", UNSET)

        def _parse_ip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_address = _parse_ip_address(d.pop("ip_address", UNSET))

        user_agent = d.pop("user_agent", UNSET)

        device_approval_details_response = cls(
            id=id,
            created_at=created_at,
            expires_at=expires_at,
            requires_verification=requires_verification,
            device_name=device_name,
            ip_address=ip_address,
            user_agent=user_agent,
        )

        device_approval_details_response.additional_properties = d
        return device_approval_details_response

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
