from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_approval_status_response_status_enum import (
    DeviceApprovalStatusResponseStatusEnum,
    check_device_approval_status_response_status_enum,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceApprovalStatusResponse")


@_attrs_define
class DeviceApprovalStatusResponse:
    """
    Attributes:
        status (DeviceApprovalStatusResponseStatusEnum): * `pending` - pending
            * `claimed` - claimed
            * `approved` - approved
            * `denied` - denied
            * `expired` - expired
        match_number (str | Unset): Show this on the new device once the status is `claimed`.
        username (str | Unset): Account the device is now signed in to.
        access_token (str | Unset):
        refresh_token (str | Unset):
    """

    status: DeviceApprovalStatusResponseStatusEnum
    match_number: str | Unset = UNSET
    username: str | Unset = UNSET
    access_token: str | Unset = UNSET
    refresh_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        match_number = self.match_number

        username = self.username

        access_token = self.access_token

        refresh_token = self.refresh_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if match_number is not UNSET:
            field_dict["match_number"] = match_number
        if username is not UNSET:
            field_dict["username"] = username
        if access_token is not UNSET:
            field_dict["access_token"] = access_token
        if refresh_token is not UNSET:
            field_dict["refresh_token"] = refresh_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_device_approval_status_response_status_enum(d.pop("status"))

        match_number = d.pop("match_number", UNSET)

        username = d.pop("username", UNSET)

        access_token = d.pop("access_token", UNSET)

        refresh_token = d.pop("refresh_token", UNSET)

        device_approval_status_response = cls(
            status=status,
            match_number=match_number,
            username=username,
            access_token=access_token,
            refresh_token=refresh_token,
        )

        device_approval_status_response.additional_properties = d
        return device_approval_status_response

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
