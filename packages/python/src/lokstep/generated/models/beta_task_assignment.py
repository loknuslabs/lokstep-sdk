from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.beta_task_assignment_status_enum import BetaTaskAssignmentStatusEnum
from ..models.beta_task_assignment_status_enum import check_beta_task_assignment_status_enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="BetaTaskAssignment")


@_attrs_define
class BetaTaskAssignment:
    """
    Attributes:
        id (UUID):
        task (UUID):
        tester (UUID):
        program_tester (None | UUID):
        started_at (datetime.datetime | None):
        assigned_at (datetime.datetime):
        updated_at (datetime.datetime):
        status (BetaTaskAssignmentStatusEnum | Unset): * `assigned` - Assigned
            * `in_progress` - In Progress
            * `completed` - Completed
            * `skipped` - Skipped
            * `rejected` - Rejected
        notes (str | Unset):
        completed_at (datetime.datetime | None | Unset):
    """

    id: UUID
    task: UUID
    tester: UUID
    program_tester: None | UUID
    started_at: datetime.datetime | None
    assigned_at: datetime.datetime
    updated_at: datetime.datetime
    status: BetaTaskAssignmentStatusEnum | Unset = UNSET
    notes: str | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        task = str(self.task)

        tester = str(self.tester)

        program_tester: None | str
        if isinstance(self.program_tester, UUID):
            program_tester = str(self.program_tester)
        else:
            program_tester = self.program_tester

        started_at: None | str
        if isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        assigned_at = self.assigned_at.isoformat()

        updated_at = self.updated_at.isoformat()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        notes = self.notes

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "task": task,
                "tester": tester,
                "program_tester": program_tester,
                "started_at": started_at,
                "assigned_at": assigned_at,
                "updated_at": updated_at,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if notes is not UNSET:
            field_dict["notes"] = notes
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        task = UUID(d.pop("task"))

        tester = UUID(d.pop("tester"))

        def _parse_program_tester(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                program_tester_type_0 = UUID(data)

                return program_tester_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        program_tester = _parse_program_tester(d.pop("program_tester"))

        def _parse_started_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        started_at = _parse_started_at(d.pop("started_at"))

        assigned_at = datetime.datetime.fromisoformat(d.pop("assigned_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _status = d.pop("status", UNSET)
        status: BetaTaskAssignmentStatusEnum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_beta_task_assignment_status_enum(_status)

        notes = d.pop("notes", UNSET)

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        beta_task_assignment = cls(
            id=id,
            task=task,
            tester=tester,
            program_tester=program_tester,
            started_at=started_at,
            assigned_at=assigned_at,
            updated_at=updated_at,
            status=status,
            notes=notes,
            completed_at=completed_at,
        )

        beta_task_assignment.additional_properties = d
        return beta_task_assignment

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
