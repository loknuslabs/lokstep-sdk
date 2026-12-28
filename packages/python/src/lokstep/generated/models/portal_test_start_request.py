from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.portal_test_step_enum import PortalTestStepEnum, check_portal_test_step_enum

T = TypeVar("T", bound="PortalTestStartRequest")


@_attrs_define
class PortalTestStartRequest:
    """
    Attributes:
        case (PortalTestStepEnum): * `paid` - Payment succeeded
            * `canceled` - Payment canceled
            * `declined` - Card declined
            * `refunded` - Refunded
        return_url (str): A page of the LokStep dashboard to come back to.
    """

    case: PortalTestStepEnum
    return_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        case: str = self.case

        return_url = self.return_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "case": case,
                "return_url": return_url,
            }
        )

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("case", (None, str(self.case).encode(), "text/plain")))

        files.append(("return_url", (None, str(self.return_url).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        case = check_portal_test_step_enum(d.pop("case"))

        return_url = d.pop("return_url")

        portal_test_start_request = cls(
            case=case,
            return_url=return_url,
        )

        portal_test_start_request.additional_properties = d
        return portal_test_start_request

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
