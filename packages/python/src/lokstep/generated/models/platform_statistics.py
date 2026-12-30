from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.platform_amount import PlatformAmount
    from ..models.platform_count import PlatformCount


T = TypeVar("T", bound="PlatformStatistics")


@_attrs_define
class PlatformStatistics:
    """
    Attributes:
        since (datetime.datetime): Seven days ago.
        organizations (PlatformCount):
        people (PlatformCount):
        apps (PlatformCount):
        active_licenses (int):
        license_checks (int): License checks by apps since `since`.
        collected (list[PlatformAmount]): Paid since `since`, less refunds, per currency.
    """

    since: datetime.datetime
    organizations: PlatformCount
    people: PlatformCount
    apps: PlatformCount
    active_licenses: int
    license_checks: int
    collected: list[PlatformAmount]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        since = self.since.isoformat()

        organizations = self.organizations.to_dict()

        people = self.people.to_dict()

        apps = self.apps.to_dict()

        active_licenses = self.active_licenses

        license_checks = self.license_checks

        collected = []
        for collected_item_data in self.collected:
            collected_item = collected_item_data.to_dict()
            collected.append(collected_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "since": since,
                "organizations": organizations,
                "people": people,
                "apps": apps,
                "active_licenses": active_licenses,
                "license_checks": license_checks,
                "collected": collected,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.platform_amount import PlatformAmount  # noqa: PLC0415
        from ..models.platform_count import PlatformCount  # noqa: PLC0415

        d = dict(src_dict)
        since = datetime.datetime.fromisoformat(d.pop("since"))

        organizations = PlatformCount.from_dict(d.pop("organizations"))

        people = PlatformCount.from_dict(d.pop("people"))

        apps = PlatformCount.from_dict(d.pop("apps"))

        active_licenses = d.pop("active_licenses")

        license_checks = d.pop("license_checks")

        collected = []
        _collected = d.pop("collected")
        for collected_item_data in _collected:
            collected_item = PlatformAmount.from_dict(collected_item_data)

            collected.append(collected_item)

        platform_statistics = cls(
            since=since,
            organizations=organizations,
            people=people,
            apps=apps,
            active_licenses=active_licenses,
            license_checks=license_checks,
            collected=collected,
        )

        platform_statistics.additional_properties = d
        return platform_statistics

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
