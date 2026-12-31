from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.beta_task_priority_enum import BetaTaskPriorityEnum, check_beta_task_priority_enum
from ..models.beta_task_status_enum import BetaTaskStatusEnum, check_beta_task_status_enum
from ..models.task_type_enum import TaskTypeEnum, check_task_type_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="BetaTask")


@_attrs_define
class BetaTask:
    """
    Attributes:
        id (UUID):
        beta_program (UUID):
        title (str):
        description (str):
        created_by (int | None):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        build (None | Unset | UUID):
        instructions (str | Unset):
        priority (BetaTaskPriorityEnum | Unset): * `low` - Low
            * `normal` - Normal
            * `high` - High
            * `critical` - Critical
        task_type (TaskTypeEnum | Unset): * `general` - General
            * `feature_testing` - Feature testing
            * `bug_reproduction` - Bug reproduction
            * `performance` - Performance
            * `compatibility` - Compatibility
            * `usability` - Usability
            * `custom` - Custom
        status (BetaTaskStatusEnum | Unset): * `draft` - Draft
            * `published` - Published
            * `closed` - Closed
            * `archived` - Archived
        is_required (bool | Unset):
        for_all_testers (bool | Unset): Everyone who tests gets this task once it is published, also people who join
            later.
        sort_order (int | Unset):
        available_from (datetime.datetime | None | Unset):
        due_date (datetime.datetime | None | Unset):
    """

    id: UUID
    beta_program: UUID
    title: str
    description: str
    created_by: int | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    build: None | Unset | UUID = UNSET
    instructions: str | Unset = UNSET
    priority: BetaTaskPriorityEnum | Unset = UNSET
    task_type: TaskTypeEnum | Unset = UNSET
    status: BetaTaskStatusEnum | Unset = UNSET
    is_required: bool | Unset = UNSET
    for_all_testers: bool | Unset = UNSET
    sort_order: int | Unset = UNSET
    available_from: datetime.datetime | None | Unset = UNSET
    due_date: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        beta_program = str(self.beta_program)

        title = self.title

        description = self.description

        created_by: int | None
        created_by = self.created_by

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        build: None | str | Unset
        if isinstance(self.build, Unset):
            build = UNSET
        elif isinstance(self.build, UUID):
            build = str(self.build)
        else:
            build = self.build

        instructions = self.instructions

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority

        task_type: str | Unset = UNSET
        if not isinstance(self.task_type, Unset):
            task_type = self.task_type

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        is_required = self.is_required

        for_all_testers = self.for_all_testers

        sort_order = self.sort_order

        available_from: None | str | Unset
        if isinstance(self.available_from, Unset):
            available_from = UNSET
        elif isinstance(self.available_from, datetime.datetime):
            available_from = self.available_from.isoformat()
        else:
            available_from = self.available_from

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        elif isinstance(self.due_date, datetime.datetime):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "beta_program": beta_program,
                "title": title,
                "description": description,
                "created_by": created_by,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if build is not UNSET:
            field_dict["build"] = build
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if priority is not UNSET:
            field_dict["priority"] = priority
        if task_type is not UNSET:
            field_dict["task_type"] = task_type
        if status is not UNSET:
            field_dict["status"] = status
        if is_required is not UNSET:
            field_dict["is_required"] = is_required
        if for_all_testers is not UNSET:
            field_dict["for_all_testers"] = for_all_testers
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order
        if available_from is not UNSET:
            field_dict["available_from"] = available_from
        if due_date is not UNSET:
            field_dict["due_date"] = due_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        beta_program = UUID(d.pop("beta_program"))

        title = d.pop("title")

        description = d.pop("description")

        def _parse_created_by(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        created_by = _parse_created_by(d.pop("created_by"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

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

        instructions = d.pop("instructions", UNSET)

        _priority = d.pop("priority", UNSET)
        priority: BetaTaskPriorityEnum | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = check_beta_task_priority_enum(_priority)

        _task_type = d.pop("task_type", UNSET)
        task_type: TaskTypeEnum | Unset
        if isinstance(_task_type, Unset):
            task_type = UNSET
        else:
            task_type = check_task_type_enum(_task_type)

        _status = d.pop("status", UNSET)
        status: BetaTaskStatusEnum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_beta_task_status_enum(_status)

        is_required = d.pop("is_required", UNSET)

        for_all_testers = d.pop("for_all_testers", UNSET)

        sort_order = d.pop("sort_order", UNSET)

        def _parse_available_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                available_from_type_0 = datetime.datetime.fromisoformat(data)

                return available_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        available_from = _parse_available_from(d.pop("available_from", UNSET))

        def _parse_due_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.datetime.fromisoformat(data)

                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        due_date = _parse_due_date(d.pop("due_date", UNSET))

        beta_task = cls(
            id=id,
            beta_program=beta_program,
            title=title,
            description=description,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            build=build,
            instructions=instructions,
            priority=priority,
            task_type=task_type,
            status=status,
            is_required=is_required,
            for_all_testers=for_all_testers,
            sort_order=sort_order,
            available_from=available_from,
            due_date=due_date,
        )

        beta_task.additional_properties = d
        return beta_task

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
