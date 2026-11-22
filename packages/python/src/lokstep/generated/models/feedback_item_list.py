from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.feedback_type_cb_4_enum import check_feedback_type_cb_4_enum
from ..models.feedback_type_cb_4_enum import FeedbackTypeCb4Enum
from ..models.priority_e88_enum import check_priority_e88_enum
from ..models.priority_e88_enum import PriorityE88Enum
from ..models.status_4e4_enum import check_status_4e4_enum
from ..models.status_4e4_enum import Status4E4Enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="FeedbackItemList")


@_attrs_define
class FeedbackItemList:
    """
    Attributes:
        id (UUID):
        title (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        user (int | None | Unset):
        assigned_to (int | None | Unset):
        feedback_type (FeedbackTypeCb4Enum | Unset): * `feedback` - Feedback
            * `support` - Support
            * `feature_request` - Feature Request
        status (Status4E4Enum | Unset): * `open` - Open
            * `triaged` - Triaged
            * `in_progress` - In Progress
            * `blocked` - Blocked
            * `resolved` - Resolved
            * `closed` - Closed
        priority (PriorityE88Enum | Unset): * `low` - Low
            * `medium` - Medium
            * `high` - High
            * `critical` - Critical
        category (str | Unset):
        anonymous (bool | Unset):
        tags (list[int] | Unset):
    """

    id: UUID
    title: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    user: int | None | Unset = UNSET
    assigned_to: int | None | Unset = UNSET
    feedback_type: FeedbackTypeCb4Enum | Unset = UNSET
    status: Status4E4Enum | Unset = UNSET
    priority: PriorityE88Enum | Unset = UNSET
    category: str | Unset = UNSET
    anonymous: bool | Unset = UNSET
    tags: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        title = self.title

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        user: int | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        assigned_to: int | None | Unset
        if isinstance(self.assigned_to, Unset):
            assigned_to = UNSET
        else:
            assigned_to = self.assigned_to

        feedback_type: str | Unset = UNSET
        if not isinstance(self.feedback_type, Unset):
            feedback_type = self.feedback_type

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority

        category = self.category

        anonymous = self.anonymous

        tags: list[int] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if user is not UNSET:
            field_dict["user"] = user
        if assigned_to is not UNSET:
            field_dict["assigned_to"] = assigned_to
        if feedback_type is not UNSET:
            field_dict["feedback_type"] = feedback_type
        if status is not UNSET:
            field_dict["status"] = status
        if priority is not UNSET:
            field_dict["priority"] = priority
        if category is not UNSET:
            field_dict["category"] = category
        if anonymous is not UNSET:
            field_dict["anonymous"] = anonymous
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        title = d.pop("title")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_user(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        def _parse_assigned_to(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        assigned_to = _parse_assigned_to(d.pop("assigned_to", UNSET))

        _feedback_type = d.pop("feedback_type", UNSET)
        feedback_type: FeedbackTypeCb4Enum | Unset
        if isinstance(_feedback_type, Unset):
            feedback_type = UNSET
        else:
            feedback_type = check_feedback_type_cb_4_enum(_feedback_type)

        _status = d.pop("status", UNSET)
        status: Status4E4Enum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_status_4e4_enum(_status)

        _priority = d.pop("priority", UNSET)
        priority: PriorityE88Enum | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = check_priority_e88_enum(_priority)

        category = d.pop("category", UNSET)

        anonymous = d.pop("anonymous", UNSET)

        tags = cast(list[int], d.pop("tags", UNSET))

        feedback_item_list = cls(
            id=id,
            title=title,
            created_at=created_at,
            updated_at=updated_at,
            user=user,
            assigned_to=assigned_to,
            feedback_type=feedback_type,
            status=status,
            priority=priority,
            category=category,
            anonymous=anonymous,
            tags=tags,
        )

        feedback_item_list.additional_properties = d
        return feedback_item_list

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
