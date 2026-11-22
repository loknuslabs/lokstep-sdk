from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.beta_task_assignment_status_enum import BetaTaskAssignmentStatusEnum
from ..models.beta_task_assignment_status_enum import check_beta_task_assignment_status_enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="PatchedBetaTaskAssignmentRequest")


@_attrs_define
class PatchedBetaTaskAssignmentRequest:
    """
    Attributes:
        task (UUID | Unset):
        tester (UUID | Unset):
        status (BetaTaskAssignmentStatusEnum | Unset): * `assigned` - Assigned
            * `in_progress` - In Progress
            * `completed` - Completed
            * `skipped` - Skipped
            * `rejected` - Rejected
        notes (str | Unset):
        completed_at (datetime.datetime | None | Unset):
    """

    task: UUID | Unset = UNSET
    tester: UUID | Unset = UNSET
    status: BetaTaskAssignmentStatusEnum | Unset = UNSET
    notes: str | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        task: str | Unset = UNSET
        if not isinstance(self.task, Unset):
            task = str(self.task)

        tester: str | Unset = UNSET
        if not isinstance(self.tester, Unset):
            tester = str(self.tester)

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
        field_dict.update({})
        if task is not UNSET:
            field_dict["task"] = task
        if tester is not UNSET:
            field_dict["tester"] = tester
        if status is not UNSET:
            field_dict["status"] = status
        if notes is not UNSET:
            field_dict["notes"] = notes
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.task, Unset):
            files.append(("task", (None, str(self.task), "text/plain")))

        if not isinstance(self.tester, Unset):
            files.append(("tester", (None, str(self.tester), "text/plain")))

        if not isinstance(self.status, Unset):
            files.append(("status", (None, str(self.status).encode(), "text/plain")))

        if not isinstance(self.notes, Unset):
            files.append(("notes", (None, str(self.notes).encode(), "text/plain")))

        if not isinstance(self.completed_at, Unset):
            if isinstance(self.completed_at, datetime.datetime):
                files.append(
                    ("completed_at", (None, self.completed_at.isoformat().encode(), "text/plain"))
                )
            else:
                files.append(
                    ("completed_at", (None, str(self.completed_at).encode(), "text/plain"))
                )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _task = d.pop("task", UNSET)
        task: UUID | Unset
        if isinstance(_task, Unset):
            task = UNSET
        else:
            task = UUID(_task)

        _tester = d.pop("tester", UNSET)
        tester: UUID | Unset
        if isinstance(_tester, Unset):
            tester = UNSET
        else:
            tester = UUID(_tester)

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

        patched_beta_task_assignment_request = cls(
            task=task,
            tester=tester,
            status=status,
            notes=notes,
            completed_at=completed_at,
        )

        patched_beta_task_assignment_request.additional_properties = d
        return patched_beta_task_assignment_request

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
