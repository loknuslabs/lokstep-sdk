from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="BetaTesterActivityRequest")


@_attrs_define
class BetaTesterActivityRequest:
    """
    Attributes:
        tester (UUID):
        event_type (str):
        program (None | Unset | UUID): The program that this belongs to, such as the one a download was started from.
            The tester has to be in it, and it has to offer the build. Without it, a program that offers the build is
            chosen.
        build (None | Unset | UUID):
        reference_id (None | Unset | UUID):
        metadata (Any | Unset):
    """

    tester: UUID
    event_type: str
    program: None | Unset | UUID = UNSET
    build: None | Unset | UUID = UNSET
    reference_id: None | Unset | UUID = UNSET
    metadata: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tester = str(self.tester)

        event_type = self.event_type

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
                "tester": tester,
                "event_type": event_type,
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

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("tester", (None, str(self.tester), "text/plain")))

        files.append(("event_type", (None, str(self.event_type).encode(), "text/plain")))

        if not isinstance(self.program, Unset):
            if isinstance(self.program, UUID):
                files.append(("program", (None, str(self.program), "text/plain")))
            else:
                files.append(("program", (None, str(self.program).encode(), "text/plain")))

        if not isinstance(self.build, Unset):
            if isinstance(self.build, UUID):
                files.append(("build", (None, str(self.build), "text/plain")))
            else:
                files.append(("build", (None, str(self.build).encode(), "text/plain")))

        if not isinstance(self.reference_id, Unset):
            if isinstance(self.reference_id, UUID):
                files.append(("reference_id", (None, str(self.reference_id), "text/plain")))
            else:
                files.append(
                    ("reference_id", (None, str(self.reference_id).encode(), "text/plain"))
                )

        if not isinstance(self.metadata, Unset):
            files.append(("metadata", (None, str(self.metadata).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tester = UUID(d.pop("tester"))

        event_type = d.pop("event_type")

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

        beta_tester_activity_request = cls(
            tester=tester,
            event_type=event_type,
            program=program,
            build=build,
            reference_id=reference_id,
            metadata=metadata,
        )

        beta_tester_activity_request.additional_properties = d
        return beta_tester_activity_request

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
