from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.app_ci_trust import AppCITrust


T = TypeVar("T", bound="CITrustResponse")


@_attrs_define
class CITrustResponse:
    """
    Attributes:
        trusts (list[AppCITrust]):
    """

    trusts: list[AppCITrust]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        trusts = []
        for trusts_item_data in self.trusts:
            trusts_item = trusts_item_data.to_dict()
            trusts.append(trusts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "trusts": trusts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_ci_trust import AppCITrust  # noqa: PLC0415

        d = dict(src_dict)
        trusts = []
        _trusts = d.pop("trusts")
        for trusts_item_data in _trusts:
            trusts_item = AppCITrust.from_dict(trusts_item_data)

            trusts.append(trusts_item)

        ci_trust_response = cls(
            trusts=trusts,
        )

        ci_trust_response.additional_properties = d
        return ci_trust_response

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
