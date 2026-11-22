from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import cast
from uuid import UUID


T = TypeVar("T", bound="FeedbackAttachmentRequest")


@_attrs_define
class FeedbackAttachmentRequest:
    """
    Attributes:
        file (File):
        feedback_item (None | Unset | UUID):
        support_ticket (None | Unset | UUID):
        feature_request (None | Unset | UUID):
        filename (str | Unset):
        content_type (str | Unset):
        uploaded_by (int | None | Unset):
    """

    file: File
    feedback_item: None | Unset | UUID = UNSET
    support_ticket: None | Unset | UUID = UNSET
    feature_request: None | Unset | UUID = UNSET
    filename: str | Unset = UNSET
    content_type: str | Unset = UNSET
    uploaded_by: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file.to_tuple()

        feedback_item: None | str | Unset
        if isinstance(self.feedback_item, Unset):
            feedback_item = UNSET
        elif isinstance(self.feedback_item, UUID):
            feedback_item = str(self.feedback_item)
        else:
            feedback_item = self.feedback_item

        support_ticket: None | str | Unset
        if isinstance(self.support_ticket, Unset):
            support_ticket = UNSET
        elif isinstance(self.support_ticket, UUID):
            support_ticket = str(self.support_ticket)
        else:
            support_ticket = self.support_ticket

        feature_request: None | str | Unset
        if isinstance(self.feature_request, Unset):
            feature_request = UNSET
        elif isinstance(self.feature_request, UUID):
            feature_request = str(self.feature_request)
        else:
            feature_request = self.feature_request

        filename = self.filename

        content_type = self.content_type

        uploaded_by: int | None | Unset
        if isinstance(self.uploaded_by, Unset):
            uploaded_by = UNSET
        else:
            uploaded_by = self.uploaded_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file": file,
            }
        )
        if feedback_item is not UNSET:
            field_dict["feedback_item"] = feedback_item
        if support_ticket is not UNSET:
            field_dict["support_ticket"] = support_ticket
        if feature_request is not UNSET:
            field_dict["feature_request"] = feature_request
        if filename is not UNSET:
            field_dict["filename"] = filename
        if content_type is not UNSET:
            field_dict["content_type"] = content_type
        if uploaded_by is not UNSET:
            field_dict["uploaded_by"] = uploaded_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = File(payload=BytesIO(d.pop("file")))

        def _parse_feedback_item(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                feedback_item_type_0 = UUID(data)

                return feedback_item_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        feedback_item = _parse_feedback_item(d.pop("feedback_item", UNSET))

        def _parse_support_ticket(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                support_ticket_type_0 = UUID(data)

                return support_ticket_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        support_ticket = _parse_support_ticket(d.pop("support_ticket", UNSET))

        def _parse_feature_request(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                feature_request_type_0 = UUID(data)

                return feature_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        feature_request = _parse_feature_request(d.pop("feature_request", UNSET))

        filename = d.pop("filename", UNSET)

        content_type = d.pop("content_type", UNSET)

        def _parse_uploaded_by(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        uploaded_by = _parse_uploaded_by(d.pop("uploaded_by", UNSET))

        feedback_attachment_request = cls(
            file=file,
            feedback_item=feedback_item,
            support_ticket=support_ticket,
            feature_request=feature_request,
            filename=filename,
            content_type=content_type,
            uploaded_by=uploaded_by,
        )

        feedback_attachment_request.additional_properties = d
        return feedback_attachment_request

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
