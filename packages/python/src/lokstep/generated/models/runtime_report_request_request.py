from __future__ import annotations

import json
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.runtime_report_kind_enum import RuntimeReportKindEnum, check_runtime_report_kind_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runtime_report_context_request import RuntimeReportContextRequest


T = TypeVar("T", bound="RuntimeReportRequestRequest")


@_attrs_define
class RuntimeReportRequestRequest:
    """
    Attributes:
        license_key (str):
        kind (RuntimeReportKindEnum): * `problem` - Problem
            * `feature_request` - Feature request
            * `review` - Review
        title (str):
        message (str):
        installation_id (None | str | Unset):
        build_id (None | Unset | UUID):
        context (RuntimeReportContextRequest | Unset): What the report is about. Free text from the app, shown to
            reviewers as it is.
        diagnostics (str | Unset): Problem reports only. Remove personal data before sending. Default: ''.
        rating (int | Unset): Reviews only, required
        publish_allowed (bool | Unset): Reviews only: the author agrees to have it shown publicly Default: False.
    """

    license_key: str
    kind: RuntimeReportKindEnum
    title: str
    message: str
    installation_id: None | str | Unset = UNSET
    build_id: None | Unset | UUID = UNSET
    context: RuntimeReportContextRequest | Unset = UNSET
    diagnostics: str | Unset = ""
    rating: int | Unset = UNSET
    publish_allowed: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        license_key = self.license_key

        kind: str = self.kind

        title = self.title

        message = self.message

        installation_id: None | str | Unset
        if isinstance(self.installation_id, Unset):
            installation_id = UNSET
        else:
            installation_id = self.installation_id

        build_id: None | str | Unset
        if isinstance(self.build_id, Unset):
            build_id = UNSET
        elif isinstance(self.build_id, UUID):
            build_id = str(self.build_id)
        else:
            build_id = self.build_id

        context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.context, Unset):
            context = self.context.to_dict()

        diagnostics = self.diagnostics

        rating = self.rating

        publish_allowed = self.publish_allowed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "license_key": license_key,
                "kind": kind,
                "title": title,
                "message": message,
            }
        )
        if installation_id is not UNSET:
            field_dict["installation_id"] = installation_id
        if build_id is not UNSET:
            field_dict["build_id"] = build_id
        if context is not UNSET:
            field_dict["context"] = context
        if diagnostics is not UNSET:
            field_dict["diagnostics"] = diagnostics
        if rating is not UNSET:
            field_dict["rating"] = rating
        if publish_allowed is not UNSET:
            field_dict["publish_allowed"] = publish_allowed

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("license_key", (None, str(self.license_key).encode(), "text/plain")))

        files.append(("kind", (None, str(self.kind).encode(), "text/plain")))

        files.append(("title", (None, str(self.title).encode(), "text/plain")))

        files.append(("message", (None, str(self.message).encode(), "text/plain")))

        if not isinstance(self.installation_id, Unset):
            if isinstance(self.installation_id, str):
                files.append(
                    ("installation_id", (None, str(self.installation_id).encode(), "text/plain"))
                )
            else:
                files.append(
                    ("installation_id", (None, str(self.installation_id).encode(), "text/plain"))
                )

        if not isinstance(self.build_id, Unset):
            if isinstance(self.build_id, UUID):
                files.append(("build_id", (None, str(self.build_id), "text/plain")))
            else:
                files.append(("build_id", (None, str(self.build_id).encode(), "text/plain")))

        if not isinstance(self.context, Unset):
            files.append(
                ("context", (None, json.dumps(self.context.to_dict()).encode(), "application/json"))
            )

        if not isinstance(self.diagnostics, Unset):
            files.append(("diagnostics", (None, str(self.diagnostics).encode(), "text/plain")))

        if not isinstance(self.rating, Unset):
            files.append(("rating", (None, str(self.rating).encode(), "text/plain")))

        if not isinstance(self.publish_allowed, Unset):
            files.append(
                ("publish_allowed", (None, str(self.publish_allowed).encode(), "text/plain"))
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_report_context_request import RuntimeReportContextRequest  # noqa: PLC0415

        d = dict(src_dict)
        license_key = d.pop("license_key")

        kind = check_runtime_report_kind_enum(d.pop("kind"))

        title = d.pop("title")

        message = d.pop("message")

        def _parse_installation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        installation_id = _parse_installation_id(d.pop("installation_id", UNSET))

        def _parse_build_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                build_id_type_0 = UUID(data)

                return build_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        build_id = _parse_build_id(d.pop("build_id", UNSET))

        _context = d.pop("context", UNSET)
        context: RuntimeReportContextRequest | Unset
        if isinstance(_context, Unset):
            context = UNSET
        else:
            context = RuntimeReportContextRequest.from_dict(_context)

        diagnostics = d.pop("diagnostics", UNSET)

        rating = d.pop("rating", UNSET)

        publish_allowed = d.pop("publish_allowed", UNSET)

        runtime_report_request_request = cls(
            license_key=license_key,
            kind=kind,
            title=title,
            message=message,
            installation_id=installation_id,
            build_id=build_id,
            context=context,
            diagnostics=diagnostics,
            rating=rating,
            publish_allowed=publish_allowed,
        )

        runtime_report_request_request.additional_properties = d
        return runtime_report_request_request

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
