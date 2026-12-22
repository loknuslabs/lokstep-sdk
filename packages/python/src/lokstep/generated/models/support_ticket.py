from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.priority_e88_enum import PriorityE88Enum, check_priority_e88_enum
from ..models.ticket_status_enum import TicketStatusEnum, check_ticket_status_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.embedded_attachment import EmbeddedAttachment
    from ..models.embedded_external_link import EmbeddedExternalLink
    from ..models.embedded_notification_endpoint import EmbeddedNotificationEndpoint
    from ..models.embedded_tag import EmbeddedTag
    from ..models.embedded_user import EmbeddedUser


T = TypeVar("T", bound="SupportTicket")


@_attrs_define
class SupportTicket:
    """
    Attributes:
        id (UUID):
        user (EmbeddedUser): Documents a user inside another response. Never used to build one.

            Which fields are present depends on the viewer: staff get the account details, owners get their own account, and
            everyone else gets the public profile.
        title (str):
        description (str):
        attachments (list[EmbeddedAttachment]):
        external_links (list[EmbeddedExternalLink]):
        notification_endpoints (list[EmbeddedNotificationEndpoint]):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        app (Any | Unset): Application this is about. Without it, the submission does not appear in any application's
            lists.
        ticket_status (TicketStatusEnum | Unset): * `open` - Open
            * `in_progress` - In Progress
            * `resolved` - Resolved
            * `rejected` - Rejected
        priority (PriorityE88Enum | Unset): * `low` - Low
            * `medium` - Medium
            * `high` - High
            * `critical` - Critical
        category (str | Unset):
        assigned_to (EmbeddedUser | None | Unset):
        build (Any | Unset): The id of the related record, or an object describing it when the caller may see it.
        tags (list[EmbeddedTag] | Unset):
        ticket_link (None | str | Unset):
    """

    id: UUID
    user: EmbeddedUser
    title: str
    description: str
    attachments: list[EmbeddedAttachment]
    external_links: list[EmbeddedExternalLink]
    notification_endpoints: list[EmbeddedNotificationEndpoint]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    app: Any | Unset = UNSET
    ticket_status: TicketStatusEnum | Unset = UNSET
    priority: PriorityE88Enum | Unset = UNSET
    category: str | Unset = UNSET
    assigned_to: EmbeddedUser | None | Unset = UNSET
    build: Any | Unset = UNSET
    tags: list[EmbeddedTag] | Unset = UNSET
    ticket_link: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.embedded_user import EmbeddedUser  # noqa: PLC0415

        id = str(self.id)

        user = self.user.to_dict()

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

        app = self.app

        ticket_status: str | Unset = UNSET
        if not isinstance(self.ticket_status, Unset):
            ticket_status = self.ticket_status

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

        build = self.build

        tags: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = []
            for tags_item_data in self.tags:
                tags_item = tags_item_data.to_dict()
                tags.append(tags_item)

        ticket_link: None | str | Unset
        if isinstance(self.ticket_link, Unset):
            ticket_link = UNSET
        else:
            ticket_link = self.ticket_link

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "user": user,
                "title": title,
                "description": description,
                "attachments": attachments,
                "external_links": external_links,
                "notification_endpoints": notification_endpoints,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if app is not UNSET:
            field_dict["app"] = app
        if ticket_status is not UNSET:
            field_dict["ticket_status"] = ticket_status
        if priority is not UNSET:
            field_dict["priority"] = priority
        if category is not UNSET:
            field_dict["category"] = category
        if assigned_to is not UNSET:
            field_dict["assigned_to"] = assigned_to
        if build is not UNSET:
            field_dict["build"] = build
        if tags is not UNSET:
            field_dict["tags"] = tags
        if ticket_link is not UNSET:
            field_dict["ticket_link"] = ticket_link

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

        user = EmbeddedUser.from_dict(d.pop("user"))

        title = d.pop("title")

        description = d.pop("description")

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

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        app = d.pop("app", UNSET)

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

        build = d.pop("build", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: list[EmbeddedTag] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                tags_item = EmbeddedTag.from_dict(tags_item_data)

                tags.append(tags_item)

        def _parse_ticket_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticket_link = _parse_ticket_link(d.pop("ticket_link", UNSET))

        support_ticket = cls(
            id=id,
            user=user,
            title=title,
            description=description,
            attachments=attachments,
            external_links=external_links,
            notification_endpoints=notification_endpoints,
            created_at=created_at,
            updated_at=updated_at,
            app=app,
            ticket_status=ticket_status,
            priority=priority,
            category=category,
            assigned_to=assigned_to,
            build=build,
            tags=tags,
            ticket_link=ticket_link,
        )

        support_ticket.additional_properties = d
        return support_ticket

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
