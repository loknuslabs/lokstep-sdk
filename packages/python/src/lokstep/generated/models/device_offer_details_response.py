from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_offer_details_response_status_enum import (
    DeviceOfferDetailsResponseStatusEnum,
    check_device_offer_details_response_status_enum,
)

T = TypeVar("T", bound="DeviceOfferDetailsResponse")


@_attrs_define
class DeviceOfferDetailsResponse:
    """
    Attributes:
        status (DeviceOfferDetailsResponseStatusEnum): * `offered` - offered
            * `claimed` - claimed
            * `approved` - approved
            * `collected` - collected
            * `denied` - denied
            * `expired` - expired
        device_name (str): Empty until a device used the code.
        ip_address (None | str):
    """

    status: DeviceOfferDetailsResponseStatusEnum
    device_name: str
    ip_address: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        device_name = self.device_name

        ip_address: None | str
        ip_address = self.ip_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "device_name": device_name,
                "ip_address": ip_address,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_device_offer_details_response_status_enum(d.pop("status"))

        device_name = d.pop("device_name")

        def _parse_ip_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ip_address = _parse_ip_address(d.pop("ip_address"))

        device_offer_details_response = cls(
            status=status,
            device_name=device_name,
            ip_address=ip_address,
        )

        device_offer_details_response.additional_properties = d
        return device_offer_details_response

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
