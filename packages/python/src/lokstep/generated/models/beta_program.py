from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.beta_program_status_enum import BetaProgramStatusEnum
from ..models.beta_program_status_enum import check_beta_program_status_enum
from ..models.visibility_enum import check_visibility_enum
from ..models.visibility_enum import VisibilityEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="BetaProgram")


@_attrs_define
class BetaProgram:
    """
    Attributes:
        id (UUID):
        organization (None | UUID):
        app (UUID):
        name (str):
        slug (str):
        status (BetaProgramStatusEnum): * `draft` - Draft
            * `scheduled` - Scheduled
            * `active` - Active
            * `paused` - Paused
            * `completed` - Completed
            * `archived` - Archived
        created_by (int | None):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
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

    id: UUID
    organization: None | UUID
    app: UUID
    name: str
    slug: str
    status: BetaProgramStatusEnum
    created_by: int | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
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
        id = str(self.id)

        organization: None | str
        if isinstance(self.organization, UUID):
            organization = str(self.organization)
        else:
            organization = self.organization

        app = str(self.app)

        name = self.name

        slug = self.slug

        status: str = self.status

        created_by: int | None
        created_by = self.created_by

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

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
        field_dict.update(
            {
                "id": id,
                "organization": organization,
                "app": app,
                "name": name,
                "slug": slug,
                "status": status,
                "created_by": created_by,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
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

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_organization(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                organization_type_0 = UUID(data)

                return organization_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        organization = _parse_organization(d.pop("organization"))

        app = UUID(d.pop("app"))

        name = d.pop("name")

        slug = d.pop("slug")

        status = check_beta_program_status_enum(d.pop("status"))

        def _parse_created_by(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        created_by = _parse_created_by(d.pop("created_by"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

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

        beta_program = cls(
            id=id,
            organization=organization,
            app=app,
            name=name,
            slug=slug,
            status=status,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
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

        beta_program.additional_properties = d
        return beta_program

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
