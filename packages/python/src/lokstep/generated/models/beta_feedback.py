from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.beta_feedback_feedback_type_enum import BetaFeedbackFeedbackTypeEnum
from ..models.beta_feedback_feedback_type_enum import check_beta_feedback_feedback_type_enum
from ..models.priority_1_af_enum import check_priority_1_af_enum
from ..models.priority_1_af_enum import Priority1AfEnum
from ..models.priority_e88_enum import check_priority_e88_enum
from ..models.priority_e88_enum import PriorityE88Enum
from ..models.status_f65_enum import check_status_f65_enum
from ..models.status_f65_enum import StatusF65Enum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="BetaFeedback")


@_attrs_define
class BetaFeedback:
    """
    Attributes:
        id (UUID):
        beta_program (UUID):
        program_tester (None | UUID):
        title (str):
        description (str):
        resolved_at (datetime.datetime | None):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        tester (None | Unset | UUID):
        task_assignment (None | Unset | UUID):
        build (None | Unset | UUID):
        feedback_type (BetaFeedbackFeedbackTypeEnum | Unset): * `bug` - Bug
            * `feature_request` - Feature request
            * `general_feedback` - General feedback
            * `usability` - Usability
            * `performance` - Performance
            * `compatibility` - Compatibility
            * `question` - Question
        severity (PriorityE88Enum | Unset): * `low` - Low
            * `medium` - Medium
            * `high` - High
            * `critical` - Critical
        priority (Priority1AfEnum | Unset): * `low` - Low
            * `normal` - Normal
            * `high` - High
            * `urgent` - Urgent
        status (StatusF65Enum | Unset): * `submitted` - Submitted
            * `reviewing` - Reviewing
            * `accepted` - Accepted
            * `rejected` - Rejected
            * `in_progress` - In Progress
            * `resolved` - Resolved
            * `closed` - Closed
        steps_to_reproduce (str | Unset):
        expected_behavior (str | Unset):
        actual_behavior (str | Unset):
        environment (Any | Unset):
        is_public (bool | Unset):
    """

    id: UUID
    beta_program: UUID
    program_tester: None | UUID
    title: str
    description: str
    resolved_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    tester: None | Unset | UUID = UNSET
    task_assignment: None | Unset | UUID = UNSET
    build: None | Unset | UUID = UNSET
    feedback_type: BetaFeedbackFeedbackTypeEnum | Unset = UNSET
    severity: PriorityE88Enum | Unset = UNSET
    priority: Priority1AfEnum | Unset = UNSET
    status: StatusF65Enum | Unset = UNSET
    steps_to_reproduce: str | Unset = UNSET
    expected_behavior: str | Unset = UNSET
    actual_behavior: str | Unset = UNSET
    environment: Any | Unset = UNSET
    is_public: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        beta_program = str(self.beta_program)

        program_tester: None | str
        if isinstance(self.program_tester, UUID):
            program_tester = str(self.program_tester)
        else:
            program_tester = self.program_tester

        title = self.title

        description = self.description

        resolved_at: None | str
        if isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        tester: None | str | Unset
        if isinstance(self.tester, Unset):
            tester = UNSET
        elif isinstance(self.tester, UUID):
            tester = str(self.tester)
        else:
            tester = self.tester

        task_assignment: None | str | Unset
        if isinstance(self.task_assignment, Unset):
            task_assignment = UNSET
        elif isinstance(self.task_assignment, UUID):
            task_assignment = str(self.task_assignment)
        else:
            task_assignment = self.task_assignment

        build: None | str | Unset
        if isinstance(self.build, Unset):
            build = UNSET
        elif isinstance(self.build, UUID):
            build = str(self.build)
        else:
            build = self.build

        feedback_type: str | Unset = UNSET
        if not isinstance(self.feedback_type, Unset):
            feedback_type = self.feedback_type

        severity: str | Unset = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        steps_to_reproduce = self.steps_to_reproduce

        expected_behavior = self.expected_behavior

        actual_behavior = self.actual_behavior

        environment = self.environment

        is_public = self.is_public

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "beta_program": beta_program,
                "program_tester": program_tester,
                "title": title,
                "description": description,
                "resolved_at": resolved_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if tester is not UNSET:
            field_dict["tester"] = tester
        if task_assignment is not UNSET:
            field_dict["task_assignment"] = task_assignment
        if build is not UNSET:
            field_dict["build"] = build
        if feedback_type is not UNSET:
            field_dict["feedback_type"] = feedback_type
        if severity is not UNSET:
            field_dict["severity"] = severity
        if priority is not UNSET:
            field_dict["priority"] = priority
        if status is not UNSET:
            field_dict["status"] = status
        if steps_to_reproduce is not UNSET:
            field_dict["steps_to_reproduce"] = steps_to_reproduce
        if expected_behavior is not UNSET:
            field_dict["expected_behavior"] = expected_behavior
        if actual_behavior is not UNSET:
            field_dict["actual_behavior"] = actual_behavior
        if environment is not UNSET:
            field_dict["environment"] = environment
        if is_public is not UNSET:
            field_dict["is_public"] = is_public

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        beta_program = UUID(d.pop("beta_program"))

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

        title = d.pop("title")

        description = d.pop("description")

        def _parse_resolved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)

                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resolved_at = _parse_resolved_at(d.pop("resolved_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_tester(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tester_type_0 = UUID(data)

                return tester_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        tester = _parse_tester(d.pop("tester", UNSET))

        def _parse_task_assignment(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                task_assignment_type_0 = UUID(data)

                return task_assignment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        task_assignment = _parse_task_assignment(d.pop("task_assignment", UNSET))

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

        _feedback_type = d.pop("feedback_type", UNSET)
        feedback_type: BetaFeedbackFeedbackTypeEnum | Unset
        if isinstance(_feedback_type, Unset):
            feedback_type = UNSET
        else:
            feedback_type = check_beta_feedback_feedback_type_enum(_feedback_type)

        _severity = d.pop("severity", UNSET)
        severity: PriorityE88Enum | Unset
        if isinstance(_severity, Unset):
            severity = UNSET
        else:
            severity = check_priority_e88_enum(_severity)

        _priority = d.pop("priority", UNSET)
        priority: Priority1AfEnum | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = check_priority_1_af_enum(_priority)

        _status = d.pop("status", UNSET)
        status: StatusF65Enum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_status_f65_enum(_status)

        steps_to_reproduce = d.pop("steps_to_reproduce", UNSET)

        expected_behavior = d.pop("expected_behavior", UNSET)

        actual_behavior = d.pop("actual_behavior", UNSET)

        environment = d.pop("environment", UNSET)

        is_public = d.pop("is_public", UNSET)

        beta_feedback = cls(
            id=id,
            beta_program=beta_program,
            program_tester=program_tester,
            title=title,
            description=description,
            resolved_at=resolved_at,
            created_at=created_at,
            updated_at=updated_at,
            tester=tester,
            task_assignment=task_assignment,
            build=build,
            feedback_type=feedback_type,
            severity=severity,
            priority=priority,
            status=status,
            steps_to_reproduce=steps_to_reproduce,
            expected_behavior=expected_behavior,
            actual_behavior=actual_behavior,
            environment=environment,
            is_public=is_public,
        )

        beta_feedback.additional_properties = d
        return beta_feedback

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
