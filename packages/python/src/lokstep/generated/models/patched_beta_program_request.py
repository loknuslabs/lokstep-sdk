from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.visibility_enum import check_visibility_enum
from ..models.visibility_enum import VisibilityEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="PatchedBetaProgramRequest")


@_attrs_define
class PatchedBetaProgramRequest:
    """
    Attributes:
        app (UUID | Unset):
        name (str | Unset):
        description (str | Unset):
        objectives (str | Unset):
        visibility (VisibilityEnum | Unset): * `private` - Private
            * `invitation` - Invitation
        start_date (datetime.datetime | None | Unset):
        end_date (datetime.datetime | None | Unset):
        max_testers (int | Unset):
        allow_feedback (bool | Unset):
        allow_bug_reports (bool | Unset):
        allow_task_submissions (bool | Unset):
        require_task_completion (bool | Unset):
        issue_license_on_join (bool | Unset): Issue a beta license key to each tester who joins, so the program needs no
            payment.
        license_days (int | None | Unset):
        is_active (bool | Unset):
    """

    app: UUID | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    objectives: str | Unset = UNSET
    visibility: VisibilityEnum | Unset = UNSET
    start_date: datetime.datetime | None | Unset = UNSET
    end_date: datetime.datetime | None | Unset = UNSET
    max_testers: int | Unset = UNSET
    allow_feedback: bool | Unset = UNSET
    allow_bug_reports: bool | Unset = UNSET
    allow_task_submissions: bool | Unset = UNSET
    require_task_completion: bool | Unset = UNSET
    issue_license_on_join: bool | Unset = UNSET
    license_days: int | None | Unset = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        name = self.name

        description = self.description

        objectives = self.objectives

        visibility: str | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.datetime):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.datetime):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        max_testers = self.max_testers

        allow_feedback = self.allow_feedback

        allow_bug_reports = self.allow_bug_reports

        allow_task_submissions = self.allow_task_submissions

        require_task_completion = self.require_task_completion

        issue_license_on_join = self.issue_license_on_join

        license_days: int | None | Unset
        if isinstance(self.license_days, Unset):
            license_days = UNSET
        else:
            license_days = self.license_days

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if objectives is not UNSET:
            field_dict["objectives"] = objectives
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if max_testers is not UNSET:
            field_dict["max_testers"] = max_testers
        if allow_feedback is not UNSET:
            field_dict["allow_feedback"] = allow_feedback
        if allow_bug_reports is not UNSET:
            field_dict["allow_bug_reports"] = allow_bug_reports
        if allow_task_submissions is not UNSET:
            field_dict["allow_task_submissions"] = allow_task_submissions
        if require_task_completion is not UNSET:
            field_dict["require_task_completion"] = require_task_completion
        if issue_license_on_join is not UNSET:
            field_dict["issue_license_on_join"] = issue_license_on_join
        if license_days is not UNSET:
            field_dict["license_days"] = license_days
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.name, Unset):
            files.append(("name", (None, str(self.name).encode(), "text/plain")))

        if not isinstance(self.description, Unset):
            files.append(("description", (None, str(self.description).encode(), "text/plain")))

        if not isinstance(self.objectives, Unset):
            files.append(("objectives", (None, str(self.objectives).encode(), "text/plain")))

        if not isinstance(self.visibility, Unset):
            files.append(("visibility", (None, str(self.visibility).encode(), "text/plain")))

        if not isinstance(self.start_date, Unset):
            if isinstance(self.start_date, datetime.datetime):
                files.append(
                    ("start_date", (None, self.start_date.isoformat().encode(), "text/plain"))
                )
            else:
                files.append(("start_date", (None, str(self.start_date).encode(), "text/plain")))

        if not isinstance(self.end_date, Unset):
            if isinstance(self.end_date, datetime.datetime):
                files.append(("end_date", (None, self.end_date.isoformat().encode(), "text/plain")))
            else:
                files.append(("end_date", (None, str(self.end_date).encode(), "text/plain")))

        if not isinstance(self.max_testers, Unset):
            files.append(("max_testers", (None, str(self.max_testers).encode(), "text/plain")))

        if not isinstance(self.allow_feedback, Unset):
            files.append(
                ("allow_feedback", (None, str(self.allow_feedback).encode(), "text/plain"))
            )

        if not isinstance(self.allow_bug_reports, Unset):
            files.append(
                ("allow_bug_reports", (None, str(self.allow_bug_reports).encode(), "text/plain"))
            )

        if not isinstance(self.allow_task_submissions, Unset):
            files.append(
                (
                    "allow_task_submissions",
                    (None, str(self.allow_task_submissions).encode(), "text/plain"),
                )
            )

        if not isinstance(self.require_task_completion, Unset):
            files.append(
                (
                    "require_task_completion",
                    (None, str(self.require_task_completion).encode(), "text/plain"),
                )
            )

        if not isinstance(self.issue_license_on_join, Unset):
            files.append(
                (
                    "issue_license_on_join",
                    (None, str(self.issue_license_on_join).encode(), "text/plain"),
                )
            )

        if not isinstance(self.license_days, Unset):
            if isinstance(self.license_days, int):
                files.append(
                    ("license_days", (None, str(self.license_days).encode(), "text/plain"))
                )
            else:
                files.append(
                    ("license_days", (None, str(self.license_days).encode(), "text/plain"))
                )

        if not isinstance(self.is_active, Unset):
            files.append(("is_active", (None, str(self.is_active).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _app = d.pop("app", UNSET)
        app: UUID | Unset
        if isinstance(_app, Unset):
            app = UNSET
        else:
            app = UUID(_app)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        objectives = d.pop("objectives", UNSET)

        _visibility = d.pop("visibility", UNSET)
        visibility: VisibilityEnum | Unset
        if isinstance(_visibility, Unset):
            visibility = UNSET
        else:
            visibility = check_visibility_enum(_visibility)

        def _parse_start_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.datetime.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_date = _parse_start_date(d.pop("start_date", UNSET))

        def _parse_end_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.datetime.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        end_date = _parse_end_date(d.pop("end_date", UNSET))

        max_testers = d.pop("max_testers", UNSET)

        allow_feedback = d.pop("allow_feedback", UNSET)

        allow_bug_reports = d.pop("allow_bug_reports", UNSET)

        allow_task_submissions = d.pop("allow_task_submissions", UNSET)

        require_task_completion = d.pop("require_task_completion", UNSET)

        issue_license_on_join = d.pop("issue_license_on_join", UNSET)

        def _parse_license_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        license_days = _parse_license_days(d.pop("license_days", UNSET))

        is_active = d.pop("is_active", UNSET)

        patched_beta_program_request = cls(
            app=app,
            name=name,
            description=description,
            objectives=objectives,
            visibility=visibility,
            start_date=start_date,
            end_date=end_date,
            max_testers=max_testers,
            allow_feedback=allow_feedback,
            allow_bug_reports=allow_bug_reports,
            allow_task_submissions=allow_task_submissions,
            require_task_completion=require_task_completion,
            issue_license_on_join=issue_license_on_join,
            license_days=license_days,
            is_active=is_active,
        )

        patched_beta_program_request.additional_properties = d
        return patched_beta_program_request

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
