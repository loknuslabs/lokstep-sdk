from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.priority_e88_enum import PriorityE88Enum, check_priority_e88_enum
from ..models.ticket_status_enum import TicketStatusEnum, check_ticket_status_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedSupportTicketRequest")


@_attrs_define
class PatchedSupportTicketRequest:
    """
    Attributes:
        user (int | Unset):
        app (None | Unset | UUID): Application this is about. Without it, the submission does not appear in any
            application's lists.
        title (str | Unset):
        description (str | Unset):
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

    user: int | Unset = UNSET
    app: None | Unset | UUID = UNSET
    title: str | Unset = UNSET
    description: str | Unset = UNSET
    ticket_status: TicketStatusEnum | Unset = UNSET
    priority: PriorityE88Enum | Unset = UNSET
    category: str | Unset = UNSET
    assigned_to: int | None | Unset = UNSET
    build: None | Unset | UUID = UNSET
    tags: list[int] | Unset = UNSET
    ticket_link: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user = self.user

        app: None | str | Unset
        if isinstance(self.app, Unset):
            app = UNSET
        elif isinstance(self.app, UUID):
            app = str(self.app)
        else:
            app = self.app

        title = self.title

        description = self.description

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
        field_dict.update({})
        if user is not UNSET:
            field_dict["user"] = user
        if app is not UNSET:
            field_dict["app"] = app
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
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

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.user, Unset):
            files.append(("user", (None, str(self.user).encode(), "text/plain")))

        if not isinstance(self.app, Unset):
            if isinstance(self.app, UUID):
                files.append(("app", (None, str(self.app), "text/plain")))
            else:
                files.append(("app", (None, str(self.app).encode(), "text/plain")))

        if not isinstance(self.title, Unset):
            files.append(("title", (None, str(self.title).encode(), "text/plain")))

        if not isinstance(self.description, Unset):
            files.append(("description", (None, str(self.description).encode(), "text/plain")))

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

        if not isinstance(self.build, Unset):
            if isinstance(self.build, UUID):
                files.append(("build", (None, str(self.build), "text/plain")))
            else:
                files.append(("build", (None, str(self.build).encode(), "text/plain")))

        if not isinstance(self.tags, Unset):
            for tags_item_element in self.tags:
                files.append(("tags", (None, str(tags_item_element).encode(), "text/plain")))

        if not isinstance(self.ticket_link, Unset):
            if isinstance(self.ticket_link, str):
                files.append(("ticket_link", (None, str(self.ticket_link).encode(), "text/plain")))
            else:
                files.append(("ticket_link", (None, str(self.ticket_link).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user = d.pop("user", UNSET)

        def _parse_app(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                app_type_0 = UUID(data)

                return app_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        app = _parse_app(d.pop("app", UNSET))

        title = d.pop("title", UNSET)

        description = d.pop("description", UNSET)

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

        patched_support_ticket_request = cls(
            user=user,
            app=app,
            title=title,
            description=description,
            ticket_status=ticket_status,
            priority=priority,
            category=category,
            assigned_to=assigned_to,
            build=build,
            tags=tags,
            ticket_link=ticket_link,
        )

        patched_support_ticket_request.additional_properties = d
        return patched_support_ticket_request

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
