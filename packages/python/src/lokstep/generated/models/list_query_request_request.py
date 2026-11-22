from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.list_filter_item_request import ListFilterItemRequest


T = TypeVar("T", bound="ListQueryRequestRequest")


@_attrs_define
class ListQueryRequestRequest:
    """
    Attributes:
        filters (list[ListFilterItemRequest] | Unset):
        page (int | Unset):  Default: 1.
        ordering (str | Unset):
    """

    filters: list[ListFilterItemRequest] | Unset = UNSET
    page: int | Unset = 1
    ordering: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_filter_item_request import ListFilterItemRequest  # noqa: PLC0415

        filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = []
            for filters_item_data in self.filters:
                filters_item = filters_item_data.to_dict()
                filters.append(filters_item)

        page = self.page

        ordering = self.ordering

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if filters is not UNSET:
            field_dict["filters"] = filters
        if page is not UNSET:
            field_dict["page"] = page
        if ordering is not UNSET:
            field_dict["ordering"] = ordering

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        from ..models.list_filter_item_request import ListFilterItemRequest  # noqa: PLC0415

        files: types.RequestFiles = []

        if not isinstance(self.filters, Unset):
            for filters_item_element in self.filters:
                files.append(
                    (
                        "filters",
                        (
                            None,
                            json.dumps(filters_item_element.to_dict()).encode(),
                            "application/json",
                        ),
                    )
                )

        if not isinstance(self.page, Unset):
            files.append(("page", (None, str(self.page).encode(), "text/plain")))

        if not isinstance(self.ordering, Unset):
            files.append(("ordering", (None, str(self.ordering).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_filter_item_request import ListFilterItemRequest  # noqa: PLC0415

        d = dict(src_dict)
        _filters = d.pop("filters", UNSET)
        filters: list[ListFilterItemRequest] | Unset = UNSET
        if _filters is not UNSET:
            filters = []
            for filters_item_data in _filters:
                filters_item = ListFilterItemRequest.from_dict(filters_item_data)

                filters.append(filters_item)

        page = d.pop("page", UNSET)

        ordering = d.pop("ordering", UNSET)

        list_query_request_request = cls(
            filters=filters,
            page=page,
            ordering=ordering,
        )

        list_query_request_request.additional_properties = d
        return list_query_request_request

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
