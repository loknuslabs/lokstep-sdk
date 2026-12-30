from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.activity_type_enum import ActivityTypeEnum, check_activity_type_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="BetaTesterActivity")


@_attrs_define
class BetaTesterActivity:
    """
    Attributes:
        id (UUID):
        tester (UUID):
        program_tester (None | UUID):
        activity_type (ActivityTypeEnum): * `invitation_accepted` - Invitation accepted
            * `joined` - Joined an open beta
            * `program_accessed` - Program accessed
            * `build_downloaded` - Build downloaded
            * `task_started` - Task started
            * `task_completed` - Task completed
            * `feedback_submitted` - Feedback submitted
            * `bug_report_submitted` - Bug report submitted
            * `attachment_uploaded` - Attachment uploaded
            * `legacy` - Legacy
        event_type (str):
        occurred_at (datetime.datetime | None):
        created_at (datetime.datetime):
        program (None | Unset | UUID): The program that this belongs to, such as the one a download was started from.
            The tester has to be in it, and it has to offer the build. Without it, a program that offers the build is
            chosen.
        build (None | Unset | UUID):
        reference_id (None | Unset | UUID):
        metadata (Any | Unset):
    """

    id: UUID
    tester: UUID
    program_tester: None | UUID
    activity_type: ActivityTypeEnum
    event_type: str
    occurred_at: datetime.datetime | None
    created_at: datetime.datetime
    program: None | Unset | UUID = UNSET
    build: None | Unset | UUID = UNSET
    reference_id: None | Unset | UUID = UNSET
    metadata: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        tester = str(self.tester)

        program_tester: None | str
        if isinstance(self.program_tester, UUID):
            program_tester = str(self.program_tester)
        else:
            program_tester = self.program_tester

        activity_type: str = self.activity_type

        event_type = self.event_type

        occurred_at: None | str
        if isinstance(self.occurred_at, datetime.datetime):
            occurred_at = self.occurred_at.isoformat()
        else:
            occurred_at = self.occurred_at

        created_at = self.created_at.isoformat()

        program: None | str | Unset
        if isinstance(self.program, Unset):
            program = UNSET
        elif isinstance(self.program, UUID):
            program = str(self.program)
        else:
            program = self.program

        build: None | str | Unset
        if isinstance(self.build, Unset):
            build = UNSET
        elif isinstance(self.build, UUID):
            build = str(self.build)
        else:
            build = self.build

        reference_id: None | str | Unset
        if isinstance(self.reference_id, Unset):
            reference_id = UNSET
        elif isinstance(self.reference_id, UUID):
            reference_id = str(self.reference_id)
        else:
            reference_id = self.reference_id

        metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "tester": tester,
                "program_tester": program_tester,
                "activity_type": activity_type,
                "event_type": event_type,
                "occurred_at": occurred_at,
                "created_at": created_at,
            }
        )
        if program is not UNSET:
            field_dict["program"] = program
        if build is not UNSET:
            field_dict["build"] = build
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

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

        activity_type = check_activity_type_enum(d.pop("activity_type"))

        event_type = d.pop("event_type")

        def _parse_occurred_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                occurred_at_type_0 = datetime.datetime.fromisoformat(data)

                return occurred_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        occurred_at = _parse_occurred_at(d.pop("occurred_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_program(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                program_type_0 = UUID(data)

                return program_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        program = _parse_program(d.pop("program", UNSET))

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

        def _parse_reference_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reference_id_type_0 = UUID(data)

                return reference_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        reference_id = _parse_reference_id(d.pop("reference_id", UNSET))

        metadata = d.pop("metadata", UNSET)

        beta_tester_activity = cls(
            id=id,
            tester=tester,
            program_tester=program_tester,
            activity_type=activity_type,
            event_type=event_type,
            occurred_at=occurred_at,
            created_at=created_at,
            program=program,
            build=build,
            reference_id=reference_id,
            metadata=metadata,
        )

        beta_tester_activity.additional_properties = d
        return beta_tester_activity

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
