from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.portal_test_case import PortalTestCase


T = TypeVar("T", bound="PortalTest")


@_attrs_define
class PortalTest:
    """
    Attributes:
        available (bool): False while the server has no Stripe test keys.
        real_payments (bool): Whether customers can buy a license now.
        portal_url (str): Blank when the app has no portal, or it is turned off.
        cases (list[PortalTestCase]):
    """

    available: bool
    real_payments: bool
    portal_url: str
    cases: list[PortalTestCase]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        real_payments = self.real_payments

        portal_url = self.portal_url

        cases = []
        for cases_item_data in self.cases:
            cases_item = cases_item_data.to_dict()
            cases.append(cases_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "available": available,
                "real_payments": real_payments,
                "portal_url": portal_url,
                "cases": cases,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.portal_test_case import PortalTestCase  # noqa: PLC0415

        d = dict(src_dict)
        available = d.pop("available")

        real_payments = d.pop("real_payments")

        portal_url = d.pop("portal_url")

        cases = []
        _cases = d.pop("cases")
        for cases_item_data in _cases:
            cases_item = PortalTestCase.from_dict(cases_item_data)

            cases.append(cases_item)

        portal_test = cls(
            available=available,
            real_payments=real_payments,
            portal_url=portal_url,
            cases=cases,
        )

        portal_test.additional_properties = d
        return portal_test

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
