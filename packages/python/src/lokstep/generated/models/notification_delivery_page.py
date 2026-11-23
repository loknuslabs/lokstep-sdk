from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.notification_delivery import NotificationDelivery


T = TypeVar("T", bound="NotificationDeliveryPage")


@_attrs_define
class NotificationDeliveryPage:
    """
    Attributes:
        count (int):
        limit (int):
        offset (int):
        results (list[NotificationDelivery]):
    """

    count: int
    limit: int
    offset: int
    results: list[NotificationDelivery]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_delivery import NotificationDelivery  # noqa: PLC0415

        count = self.count

        limit = self.limit

        offset = self.offset

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "limit": limit,
                "offset": offset,
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_delivery import NotificationDelivery  # noqa: PLC0415

        d = dict(src_dict)
        count = d.pop("count")

        limit = d.pop("limit")

        offset = d.pop("offset")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = NotificationDelivery.from_dict(results_item_data)

            results.append(results_item)

        notification_delivery_page = cls(
            count=count,
            limit=limit,
            offset=offset,
            results=results,
        )

        notification_delivery_page.additional_properties = d
        return notification_delivery_page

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
