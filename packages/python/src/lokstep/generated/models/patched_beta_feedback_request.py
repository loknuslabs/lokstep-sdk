from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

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


T = TypeVar("T", bound="PatchedBetaFeedbackRequest")


@_attrs_define
class PatchedBetaFeedbackRequest:
    """
    Attributes:
        beta_program (UUID | Unset):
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
        title (str | Unset):
        description (str | Unset):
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

    beta_program: UUID | Unset = UNSET
    tester: None | Unset | UUID = UNSET
    task_assignment: None | Unset | UUID = UNSET
    build: None | Unset | UUID = UNSET
    feedback_type: BetaFeedbackFeedbackTypeEnum | Unset = UNSET
    title: str | Unset = UNSET
    description: str | Unset = UNSET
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
        beta_program: str | Unset = UNSET
        if not isinstance(self.beta_program, Unset):
            beta_program = str(self.beta_program)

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

        title = self.title

        description = self.description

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
        field_dict.update({})
        if beta_program is not UNSET:
            field_dict["beta_program"] = beta_program
        if tester is not UNSET:
            field_dict["tester"] = tester
        if task_assignment is not UNSET:
            field_dict["task_assignment"] = task_assignment
        if build is not UNSET:
            field_dict["build"] = build
        if feedback_type is not UNSET:
            field_dict["feedback_type"] = feedback_type
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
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

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.beta_program, Unset):
            files.append(("beta_program", (None, str(self.beta_program), "text/plain")))

        if not isinstance(self.tester, Unset):
            if isinstance(self.tester, UUID):
                files.append(("tester", (None, str(self.tester), "text/plain")))
            else:
                files.append(("tester", (None, str(self.tester).encode(), "text/plain")))

        if not isinstance(self.task_assignment, Unset):
            if isinstance(self.task_assignment, UUID):
                files.append(("task_assignment", (None, str(self.task_assignment), "text/plain")))
            else:
                files.append(
                    ("task_assignment", (None, str(self.task_assignment).encode(), "text/plain"))
                )

        if not isinstance(self.build, Unset):
            if isinstance(self.build, UUID):
                files.append(("build", (None, str(self.build), "text/plain")))
            else:
                files.append(("build", (None, str(self.build).encode(), "text/plain")))

        if not isinstance(self.feedback_type, Unset):
            files.append(("feedback_type", (None, str(self.feedback_type).encode(), "text/plain")))

        if not isinstance(self.title, Unset):
            files.append(("title", (None, str(self.title).encode(), "text/plain")))

        if not isinstance(self.description, Unset):
            files.append(("description", (None, str(self.description).encode(), "text/plain")))

        if not isinstance(self.severity, Unset):
            files.append(("severity", (None, str(self.severity).encode(), "text/plain")))

        if not isinstance(self.priority, Unset):
            files.append(("priority", (None, str(self.priority).encode(), "text/plain")))

        if not isinstance(self.status, Unset):
            files.append(("status", (None, str(self.status).encode(), "text/plain")))

        if not isinstance(self.steps_to_reproduce, Unset):
            files.append(
                ("steps_to_reproduce", (None, str(self.steps_to_reproduce).encode(), "text/plain"))
            )

        if not isinstance(self.expected_behavior, Unset):
            files.append(
                ("expected_behavior", (None, str(self.expected_behavior).encode(), "text/plain"))
            )

        if not isinstance(self.actual_behavior, Unset):
            files.append(
                ("actual_behavior", (None, str(self.actual_behavior).encode(), "text/plain"))
            )

        if not isinstance(self.environment, Unset):
            files.append(("environment", (None, str(self.environment).encode(), "text/plain")))

        if not isinstance(self.is_public, Unset):
            files.append(("is_public", (None, str(self.is_public).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _beta_program = d.pop("beta_program", UNSET)
        beta_program: UUID | Unset
        if isinstance(_beta_program, Unset):
            beta_program = UNSET
        else:
            beta_program = UUID(_beta_program)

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

        title = d.pop("title", UNSET)

        description = d.pop("description", UNSET)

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

        patched_beta_feedback_request = cls(
            beta_program=beta_program,
            tester=tester,
            task_assignment=task_assignment,
            build=build,
            feedback_type=feedback_type,
            title=title,
            description=description,
            severity=severity,
            priority=priority,
            status=status,
            steps_to_reproduce=steps_to_reproduce,
            expected_behavior=expected_behavior,
            actual_behavior=actual_behavior,
            environment=environment,
            is_public=is_public,
        )

        patched_beta_feedback_request.additional_properties = d
        return patched_beta_feedback_request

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
