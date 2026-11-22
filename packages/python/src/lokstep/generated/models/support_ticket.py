from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.priority_e88_enum import check_priority_e88_enum
from ..models.priority_e88_enum import PriorityE88Enum
from ..models.ticket_status_enum import check_ticket_status_enum
from ..models.ticket_status_enum import TicketStatusEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="SupportTicket")


@_attrs_define
class SupportTicket:
    """
    Attributes:
        id (UUID):
        user (int):
        title (str):
        description (str):
        attachments (list[UUID]):
        external_links (list[UUID]):
        notification_endpoints (list[UUID]):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        ticket_status (TicketStatusEnum | Unset): * `open` - Open
            * `in_progress` - In Progress
            * `resolved` - Resolved
            * `rejected` - Rejected
        priority (PriorityE88Enum | Unset): * `low` - Low
            * `medium` - Medium
            * `high` - High
            * `critical` - Critical
        category (str | Unset):
        assigned_to (int | None | Unset):
        build (None | Unset | UUID):
        tags (list[int] | Unset):
        ticket_link (None | str | Unset):
    """

    id: UUID
    user: int
    title: str
    description: str
    attachments: list[UUID]
    external_links: list[UUID]
    notification_endpoints: list[UUID]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    ticket_status: TicketStatusEnum | Unset = UNSET
    priority: PriorityE88Enum | Unset = UNSET
    category: str | Unset = UNSET
    assigned_to: int | None | Unset = UNSET
    build: None | Unset | UUID = UNSET
    tags: list[int] | Unset = UNSET
    ticket_link: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        user = self.user

        title = self.title

        description = self.description

        attachments = []
        for attachments_item_data in self.attachments:
            attachments_item = str(attachments_item_data)
            attachments.append(attachments_item)

        external_links = []
        for external_links_item_data in self.external_links:
            external_links_item = str(external_links_item_data)
            external_links.append(external_links_item)

        notification_endpoints = []
        for notification_endpoints_item_data in self.notification_endpoints:
            notification_endpoints_item = str(notification_endpoints_item_data)
            notification_endpoints.append(notification_endpoints_item)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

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

        build: None | str | Unset
        if isinstance(self.build, Unset):
            build = UNSET
        elif isinstance(self.build, UUID):
            build = str(self.build)
        else:
            build = self.build

        tags: list[int] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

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
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        user = d.pop("user")

        title = d.pop("title")

        description = d.pop("description")

        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = UUID(attachments_item_data)

            attachments.append(attachments_item)

        external_links = []
        _external_links = d.pop("external_links")
        for external_links_item_data in _external_links:
            external_links_item = UUID(external_links_item_data)

            external_links.append(external_links_item)

        notification_endpoints = []
        _notification_endpoints = d.pop("notification_endpoints")
        for notification_endpoints_item_data in _notification_endpoints:
            notification_endpoints_item = UUID(notification_endpoints_item_data)

            notification_endpoints.append(notification_endpoints_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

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

        def _parse_build(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                build_type_0 = UUID(data)

                return build_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        build = _parse_build(d.pop("build", UNSET))

        tags = cast(list[int], d.pop("tags", UNSET))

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
