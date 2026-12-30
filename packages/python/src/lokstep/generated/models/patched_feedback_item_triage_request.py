from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.feedback_type_cb_4_enum import FeedbackTypeCb4Enum, check_feedback_type_cb_4_enum
from ..models.priority_e88_enum import PriorityE88Enum, check_priority_e88_enum
from ..models.status_4e4_enum import Status4E4Enum, check_status_4e4_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedFeedbackItemTriageRequest")


@_attrs_define
class PatchedFeedbackItemTriageRequest:
    """
    Attributes:
        status (Status4E4Enum | Unset): * `open` - Open
            * `triaged` - Triaged
            * `in_progress` - In Progress
            * `blocked` - Blocked
            * `resolved` - Resolved
            * `closed` - Closed
        feedback_type (FeedbackTypeCb4Enum | Unset): * `feedback` - Feedback
            * `support` - Support
            * `feature_request` - Feature Request
        priority (PriorityE88Enum | Unset): * `low` - Low
            * `medium` - Medium
            * `high` - High
            * `critical` - Critical
        category (str | Unset):
        assigned_to (int | None | Unset): Someone with the role developer or admin on the app, also through the
            organization. Null: nobody.
    """

    status: Status4E4Enum | Unset = UNSET
    feedback_type: FeedbackTypeCb4Enum | Unset = UNSET
    priority: PriorityE88Enum | Unset = UNSET
    category: str | Unset = UNSET
    assigned_to: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        feedback_type: str | Unset = UNSET
        if not isinstance(self.feedback_type, Unset):
            feedback_type = self.feedback_type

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
        if status is not UNSET:
            field_dict["status"] = status
        if feedback_type is not UNSET:
            field_dict["feedback_type"] = feedback_type
        if priority is not UNSET:
            field_dict["priority"] = priority
        if category is not UNSET:
            field_dict["category"] = category
        if assigned_to is not UNSET:
            field_dict["assigned_to"] = assigned_to

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.status, Unset):
            files.append(("status", (None, str(self.status).encode(), "text/plain")))

        if not isinstance(self.feedback_type, Unset):
            files.append(("feedback_type", (None, str(self.feedback_type).encode(), "text/plain")))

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
        _status = d.pop("status", UNSET)
        status: Status4E4Enum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_status_4e4_enum(_status)

        _feedback_type = d.pop("feedback_type", UNSET)
        feedback_type: FeedbackTypeCb4Enum | Unset
        if isinstance(_feedback_type, Unset):
            feedback_type = UNSET
        else:
            feedback_type = check_feedback_type_cb_4_enum(_feedback_type)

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

        patched_feedback_item_triage_request = cls(
            status=status,
            feedback_type=feedback_type,
            priority=priority,
            category=category,
            assigned_to=assigned_to,
        )

        patched_feedback_item_triage_request.additional_properties = d
        return patched_feedback_item_triage_request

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
