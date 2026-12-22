from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.priority_e88_enum import PriorityE88Enum, check_priority_e88_enum
from ..models.request_status_enum import RequestStatusEnum, check_request_status_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.embedded_attachment import EmbeddedAttachment
    from ..models.embedded_external_link import EmbeddedExternalLink
    from ..models.embedded_notification_endpoint import EmbeddedNotificationEndpoint
    from ..models.embedded_tag import EmbeddedTag
    from ..models.embedded_user import EmbeddedUser


T = TypeVar("T", bound="FeatureRequest")


@_attrs_define
class FeatureRequest:
    """
    Attributes:
        id (UUID):
        title (str):
        description (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        attachments (list[EmbeddedAttachment]):
        external_links (list[EmbeddedExternalLink]):
        notification_endpoints (list[EmbeddedNotificationEndpoint]):
        user (EmbeddedUser | None | Unset):
        app (Any | Unset): Application this is about. Without it, the submission does not appear in any application's
            lists.
        priority (PriorityE88Enum | Unset): * `low` - Low
            * `medium` - Medium
            * `high` - High
            * `critical` - Critical
        category (str | Unset):
        assigned_to (EmbeddedUser | None | Unset):
        request_status (RequestStatusEnum | Unset): * `open` - Open
            * `under_review` - Under Review
            * `planned` - Planned
            * `in_progress` - In Progress
            * `delivered` - Delivered
            * `closed` - Closed
            * `rejected` - Rejected
            * `canceled` - Canceled
        ticket_link (None | str | Unset):
        anonymous (bool | Unset):
        tags (list[EmbeddedTag] | Unset):
    """

    id: UUID
    title: str
    description: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    attachments: list[EmbeddedAttachment]
    external_links: list[EmbeddedExternalLink]
    notification_endpoints: list[EmbeddedNotificationEndpoint]
    user: EmbeddedUser | None | Unset = UNSET
    app: Any | Unset = UNSET
    priority: PriorityE88Enum | Unset = UNSET
    category: str | Unset = UNSET
    assigned_to: EmbeddedUser | None | Unset = UNSET
    request_status: RequestStatusEnum | Unset = UNSET
    ticket_link: None | str | Unset = UNSET
    anonymous: bool | Unset = UNSET
    tags: list[EmbeddedTag] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.embedded_user import EmbeddedUser  # noqa: PLC0415

        id = str(self.id)

        title = self.title

        description = self.description

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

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

        user: dict[str, Any] | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        elif isinstance(self.user, EmbeddedUser):
            user = self.user.to_dict()
        else:
            user = self.user

        app = self.app

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority

        category = self.category

        assigned_to: dict[str, Any] | None | Unset
        if isinstance(self.assigned_to, Unset):
            assigned_to = UNSET
        elif isinstance(self.assigned_to, EmbeddedUser):
            assigned_to = self.assigned_to.to_dict()
        else:
            assigned_to = self.assigned_to

        request_status: str | Unset = UNSET
        if not isinstance(self.request_status, Unset):
            request_status = self.request_status

        ticket_link: None | str | Unset
        if isinstance(self.ticket_link, Unset):
            ticket_link = UNSET
        else:
            ticket_link = self.ticket_link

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
                "created_at": created_at,
                "updated_at": updated_at,
                "attachments": attachments,
                "external_links": external_links,
                "notification_endpoints": notification_endpoints,
            }
        )
        if user is not UNSET:
            field_dict["user"] = user
        if app is not UNSET:
            field_dict["app"] = app
        if priority is not UNSET:
            field_dict["priority"] = priority
        if category is not UNSET:
            field_dict["category"] = category
        if assigned_to is not UNSET:
            field_dict["assigned_to"] = assigned_to
        if request_status is not UNSET:
            field_dict["request_status"] = request_status
        if ticket_link is not UNSET:
            field_dict["ticket_link"] = ticket_link
        if anonymous is not UNSET:
            field_dict["anonymous"] = anonymous
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.embedded_attachment import EmbeddedAttachment  # noqa: PLC0415
        from ..models.embedded_external_link import EmbeddedExternalLink  # noqa: PLC0415
        from ..models.embedded_notification_endpoint import EmbeddedNotificationEndpoint  # noqa: PLC0415
        from ..models.embedded_tag import EmbeddedTag  # noqa: PLC0415
        from ..models.embedded_user import EmbeddedUser  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        title = d.pop("title")

        description = d.pop("description")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = EmbeddedAttachment.from_dict(attachments_item_data)

            attachments.append(attachments_item)

        external_links = []
        _external_links = d.pop("external_links")
        for external_links_item_data in _external_links:
            external_links_item = EmbeddedExternalLink.from_dict(external_links_item_data)

            external_links.append(external_links_item)

        notification_endpoints = []
        _notification_endpoints = d.pop("notification_endpoints")
        for notification_endpoints_item_data in _notification_endpoints:
            notification_endpoints_item = EmbeddedNotificationEndpoint.from_dict(
                notification_endpoints_item_data
            )

            notification_endpoints.append(notification_endpoints_item)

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

        _priority = d.pop("priority", UNSET)
        priority: PriorityE88Enum | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = check_priority_e88_enum(_priority)

        category = d.pop("category", UNSET)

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

        _request_status = d.pop("request_status", UNSET)
        request_status: RequestStatusEnum | Unset
        if isinstance(_request_status, Unset):
            request_status = UNSET
        else:
            request_status = check_request_status_enum(_request_status)

        def _parse_ticket_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticket_link = _parse_ticket_link(d.pop("ticket_link", UNSET))

        anonymous = d.pop("anonymous", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: list[EmbeddedTag] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                tags_item = EmbeddedTag.from_dict(tags_item_data)

                tags.append(tags_item)

        feature_request = cls(
            id=id,
            title=title,
            description=description,
            created_at=created_at,
            updated_at=updated_at,
            attachments=attachments,
            external_links=external_links,
            notification_endpoints=notification_endpoints,
            user=user,
            app=app,
            priority=priority,
            category=category,
            assigned_to=assigned_to,
            request_status=request_status,
            ticket_link=ticket_link,
            anonymous=anonymous,
            tags=tags,
        )

        feature_request.additional_properties = d
        return feature_request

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
