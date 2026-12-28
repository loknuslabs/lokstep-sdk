from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.license_type_enum import LicenseTypeEnum, check_license_type_enum
from ..models.portal_license_status_enum import (
    PortalLicenseStatusEnum,
    check_portal_license_status_enum,
)

if TYPE_CHECKING:
    from ..models.portal_channel_usage import PortalChannelUsage
    from ..models.portal_machine import PortalMachine


T = TypeVar("T", bound="PortalLicense")


@_attrs_define
class PortalLicense:
    """One of the caller's licenses. Pass a ``MachineLimits`` as ``limits`` in the context.

    Attributes:
        key (str): Blank while the license waits for the terms to be accepted.
        license_type (LicenseTypeEnum): * `paid` - Paid
            * `trial` - Free trial
            * `complimentary` - Complimentary
            * `beta` - Beta tester
            * `development` - Development
        status (PortalLicenseStatusEnum): * `active` - Active
            * `expired` - Expired
            * `disabled` - Disabled
            * `terms_required` - Waiting for the terms to be accepted
        created_at (datetime.datetime):
        expires_at (datetime.datetime | None):
        channels (list[PortalChannelUsage]): How many machines the license has and may have.
        machines (list[PortalMachine]):
        is_test (bool): Made up by an administrator's own portal test. Show it as a test.
    """

    key: str
    license_type: LicenseTypeEnum
    status: PortalLicenseStatusEnum
    created_at: datetime.datetime
    expires_at: datetime.datetime | None
    channels: list[PortalChannelUsage]
    machines: list[PortalMachine]
    is_test: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        license_type: str = self.license_type

        status: str = self.status

        created_at = self.created_at.isoformat()

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        channels = []
        for channels_item_data in self.channels:
            channels_item = channels_item_data.to_dict()
            channels.append(channels_item)

        machines = []
        for machines_item_data in self.machines:
            machines_item = machines_item_data.to_dict()
            machines.append(machines_item)

        is_test = self.is_test

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "license_type": license_type,
                "status": status,
                "created_at": created_at,
                "expires_at": expires_at,
                "channels": channels,
                "machines": machines,
                "is_test": is_test,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.portal_channel_usage import PortalChannelUsage  # noqa: PLC0415
        from ..models.portal_machine import PortalMachine  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        license_type = check_license_type_enum(d.pop("license_type"))

        status = check_portal_license_status_enum(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        channels = []
        _channels = d.pop("channels")
        for channels_item_data in _channels:
            channels_item = PortalChannelUsage.from_dict(channels_item_data)

            channels.append(channels_item)

        machines = []
        _machines = d.pop("machines")
        for machines_item_data in _machines:
            machines_item = PortalMachine.from_dict(machines_item_data)

            machines.append(machines_item)

        is_test = d.pop("is_test")

        portal_license = cls(
            key=key,
            license_type=license_type,
            status=status,
            created_at=created_at,
            expires_at=expires_at,
            channels=channels,
            machines=machines,
            is_test=is_test,
        )

        portal_license.additional_properties = d
        return portal_license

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
