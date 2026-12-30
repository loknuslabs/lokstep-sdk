from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.priority_e88_enum import PriorityE88Enum, check_priority_e88_enum
from ..models.ticket_status_enum import TicketStatusEnum, check_ticket_status_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedSupportTicketTriageRequest")


@_attrs_define
class PatchedSupportTicketTriageRequest:
    """
    Attributes:
        ticket_status (TicketStatusEnum | Unset): * `open` - Open
            * `in_progress` - In Progress
            * `resolved` - Resolved
            * `rejected` - Rejected
        priority (PriorityE88Enum | Unset): * `low` - Low
            * `medium` - Medium
            * `high` - High
            * `critical` - Critical
        category (str | Unset):
        assigned_to (int | None | Unset): Someone with the role developer or admin on the app, also through the
            organization. Null: nobody.
    """

    ticket_status: TicketStatusEnum | Unset = UNSET
    priority: PriorityE88Enum | Unset = UNSET
    category: str | Unset = UNSET
    assigned_to: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ticket_status: str | Unset = UNSET
        if not isinstance(self.ticket_status, Unset):
            ticket_status = self.ticket_status

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority

        category = self.category

        assigned_to: int | None | Unset
        if isinstance(self.assigned_to, Unset):
            assigned_to = UNSET
        else:
            assigned_to = self.assigned_to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ticket_status is not UNSET:
            field_dict["ticket_status"] = ticket_status
        if priority is not UNSET:
            field_dict["priority"] = priority
        if category is not UNSET:
            field_dict["category"] = category
        if assigned_to is not UNSET:
            field_dict["assigned_to"] = assigned_to

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.ticket_status, Unset):
            files.append(("ticket_status", (None, str(self.ticket_status).encode(), "text/plain")))

        if not isinstance(self.priority, Unset):
            files.append(("priority", (None, str(self.priority).encode(), "text/plain")))

        if not isinstance(self.category, Unset):
            files.append(("category", (None, str(self.category).encode(), "text/plain")))

        if not isinstance(self.assigned_to, Unset):
            if isinstance(self.assigned_to, int):
                files.append(("assigned_to", (None, str(self.assigned_to).encode(), "text/plain")))
            else:
                files.append(("assigned_to", (None, str(self.assigned_to).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _ticket_status = d.pop("ticket_status", UNSET)
        ticket_status: TicketStatusEnum | Unset
        if isinstance(_ticket_status, Unset):
            ticket_status = UNSET
        else:
            ticket_status = check_ticket_status_enum(_ticket_status)

        _priority = d.pop("priority", UNSET)
        priority: PriorityE88Enum | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = check_priority_e88_enum(_priority)

        category = d.pop("category", UNSET)

        def _parse_assigned_to(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        assigned_to = _parse_assigned_to(d.pop("assigned_to", UNSET))

        patched_support_ticket_triage_request = cls(
            ticket_status=ticket_status,
            priority=priority,
            category=category,
            assigned_to=assigned_to,
        )

        patched_support_ticket_triage_request.additional_properties = d
        return patched_support_ticket_triage_request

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
