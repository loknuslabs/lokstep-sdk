from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.feedback_type_cb_4_enum import FeedbackTypeCb4Enum, check_feedback_type_cb_4_enum
from ..models.priority_e88_enum import PriorityE88Enum, check_priority_e88_enum
from ..models.status_4e4_enum import Status4E4Enum, check_status_4e4_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.embedded_tag import EmbeddedTag
    from ..models.embedded_user import EmbeddedUser
    from ..models.external_system_link import ExternalSystemLink
    from ..models.feedback_attachment import FeedbackAttachment
    from ..models.notification_endpoint import NotificationEndpoint


T = TypeVar("T", bound="FeedbackItem")


@_attrs_define
class FeedbackItem:
    """
    Attributes:
        id (UUID):
        title (str):
        description (str):
        attachments (list[FeedbackAttachment]):
        external_links (list[ExternalSystemLink]):
        notification_endpoints (list[NotificationEndpoint]):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        user (EmbeddedUser | None | Unset):
        app (Any | Unset): Application this is about. Without it, the submission does not appear in any application's
            lists.
        assigned_to (EmbeddedUser | None | Unset):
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
        tags (list[EmbeddedTag] | Unset):
    """

    id: UUID
    title: str
    description: str
    attachments: list[FeedbackAttachment]
    external_links: list[ExternalSystemLink]
    notification_endpoints: list[NotificationEndpoint]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    user: EmbeddedUser | None | Unset = UNSET
    app: Any | Unset = UNSET
    assigned_to: EmbeddedUser | None | Unset = UNSET
    feedback_type: FeedbackTypeCb4Enum | Unset = UNSET
    status: Status4E4Enum | Unset = UNSET
    priority: PriorityE88Enum | Unset = UNSET
    category: str | Unset = UNSET
    anonymous: bool | Unset = UNSET
    tags: list[EmbeddedTag] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.embedded_user import EmbeddedUser  # noqa: PLC0415

        id = str(self.id)

        title = self.title

        description = self.description

        attachments = []
        for attachments_item_data in self.attachments:
            attachments_item = attachments_item_data.to_dict()
            attachments.append(attachments_item)

        external_links = []
        for external_links_item_data in self.external_links:
            external_links_item = external_links_item_data.to_dict()
            external_links.append(external_links_item)

        notification_endpoints = []
        for notification_endpoints_item_data in self.notification_endpoints:
            notification_endpoints_item = notification_endpoints_item_data.to_dict()
            notification_endpoints.append(notification_endpoints_item)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        user: dict[str, Any] | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        elif isinstance(self.user, EmbeddedUser):
            user = self.user.to_dict()
        else:
            user = self.user

        app = self.app

        assigned_to: dict[str, Any] | None | Unset
        if isinstance(self.assigned_to, Unset):
            assigned_to = UNSET
        elif isinstance(self.assigned_to, EmbeddedUser):
            assigned_to = self.assigned_to.to_dict()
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

        tags: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = []
            for tags_item_data in self.tags:
                tags_item = tags_item_data.to_dict()
                tags.append(tags_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "description": description,
                "attachments": attachments,
                "external_links": external_links,
                "notification_endpoints": notification_endpoints,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if user is not UNSET:
            field_dict["user"] = user
        if app is not UNSET:
            field_dict["app"] = app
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
        from ..models.embedded_tag import EmbeddedTag  # noqa: PLC0415
        from ..models.embedded_user import EmbeddedUser  # noqa: PLC0415
        from ..models.external_system_link import ExternalSystemLink  # noqa: PLC0415
        from ..models.feedback_attachment import FeedbackAttachment  # noqa: PLC0415
        from ..models.notification_endpoint import NotificationEndpoint  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        title = d.pop("title")

        description = d.pop("description")

        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = FeedbackAttachment.from_dict(attachments_item_data)

            attachments.append(attachments_item)

        external_links = []
        _external_links = d.pop("external_links")
        for external_links_item_data in _external_links:
            external_links_item = ExternalSystemLink.from_dict(external_links_item_data)

            external_links.append(external_links_item)

        notification_endpoints = []
        _notification_endpoints = d.pop("notification_endpoints")
        for notification_endpoints_item_data in _notification_endpoints:
            notification_endpoints_item = NotificationEndpoint.from_dict(
                notification_endpoints_item_data
            )

            notification_endpoints.append(notification_endpoints_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_user(data: object) -> EmbeddedUser | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                user_type_1 = EmbeddedUser.from_dict(data)

                return user_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmbeddedUser | None | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        app = d.pop("app", UNSET)

        def _parse_assigned_to(data: object) -> EmbeddedUser | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                assigned_to_type_1 = EmbeddedUser.from_dict(data)

                return assigned_to_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmbeddedUser | None | Unset, data)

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

        _tags = d.pop("tags", UNSET)
        tags: list[EmbeddedTag] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                tags_item = EmbeddedTag.from_dict(tags_item_data)

                tags.append(tags_item)

        feedback_item = cls(
            id=id,
            title=title,
            description=description,
            attachments=attachments,
            external_links=external_links,
            notification_endpoints=notification_endpoints,
            created_at=created_at,
            updated_at=updated_at,
            user=user,
            app=app,
            assigned_to=assigned_to,
            feedback_type=feedback_type,
            status=status,
            priority=priority,
            category=category,
            anonymous=anonymous,
            tags=tags,
        )

        feedback_item.additional_properties = d
        return feedback_item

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
