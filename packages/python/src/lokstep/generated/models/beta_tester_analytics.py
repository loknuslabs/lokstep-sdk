from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime


T = TypeVar("T", bound="BetaTesterAnalytics")


@_attrs_define
class BetaTesterAnalytics:
    """
    Attributes:
        tester_id (str):
        program_id (str):
        email (str):
        status (str):
        assigned_tasks (int):
        completed_tasks (int):
        completion_rate (float):
        feedback_submissions (int):
        bug_reports (int):
        last_activity_at (datetime.datetime | None):
    """

    tester_id: str
    program_id: str
    email: str
    status: str
    assigned_tasks: int
    completed_tasks: int
    completion_rate: float
    feedback_submissions: int
    bug_reports: int
    last_activity_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tester_id = self.tester_id

        program_id = self.program_id

        email = self.email

        status = self.status

        assigned_tasks = self.assigned_tasks

        completed_tasks = self.completed_tasks

        completion_rate = self.completion_rate

        feedback_submissions = self.feedback_submissions

        bug_reports = self.bug_reports

        last_activity_at: None | str
        if isinstance(self.last_activity_at, datetime.datetime):
            last_activity_at = self.last_activity_at.isoformat()
        else:
            last_activity_at = self.last_activity_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tester_id": tester_id,
                "program_id": program_id,
                "email": email,
                "status": status,
                "assigned_tasks": assigned_tasks,
                "completed_tasks": completed_tasks,
                "completion_rate": completion_rate,
                "feedback_submissions": feedback_submissions,
                "bug_reports": bug_reports,
                "last_activity_at": last_activity_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tester_id = d.pop("tester_id")

        program_id = d.pop("program_id")

        email = d.pop("email")

        status = d.pop("status")

        assigned_tasks = d.pop("assigned_tasks")

        completed_tasks = d.pop("completed_tasks")

        completion_rate = d.pop("completion_rate")

        feedback_submissions = d.pop("feedback_submissions")

        bug_reports = d.pop("bug_reports")

        def _parse_last_activity_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_activity_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_activity_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_activity_at = _parse_last_activity_at(d.pop("last_activity_at"))

        beta_tester_analytics = cls(
            tester_id=tester_id,
            program_id=program_id,
            email=email,
            status=status,
            assigned_tasks=assigned_tasks,
            completed_tasks=completed_tasks,
            completion_rate=completion_rate,
            feedback_submissions=feedback_submissions,
            bug_reports=bug_reports,
            last_activity_at=last_activity_at,
        )

        beta_tester_analytics.additional_properties = d
        return beta_tester_analytics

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
