from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="BetaFeedbackAttachment")


@_attrs_define
class BetaFeedbackAttachment:
    """
    Attributes:
        id (UUID):
        feedback (UUID):
        uploaded_by (int | None):
        file_name (str):
        content_type (str):
        file_size (int):
        checksum (str):
        uploaded_at (datetime.datetime):
    """

    id: UUID
    feedback: UUID
    uploaded_by: int | None
    file_name: str
    content_type: str
    file_size: int
    checksum: str
    uploaded_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        feedback = str(self.feedback)

        uploaded_by: int | None
        uploaded_by = self.uploaded_by

        file_name = self.file_name

        content_type = self.content_type

        file_size = self.file_size

        checksum = self.checksum

        uploaded_at = self.uploaded_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "feedback": feedback,
                "uploaded_by": uploaded_by,
                "file_name": file_name,
                "content_type": content_type,
                "file_size": file_size,
                "checksum": checksum,
                "uploaded_at": uploaded_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        feedback = UUID(d.pop("feedback"))

        def _parse_uploaded_by(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        uploaded_by = _parse_uploaded_by(d.pop("uploaded_by"))

        file_name = d.pop("file_name")

        content_type = d.pop("content_type")

        file_size = d.pop("file_size")

        checksum = d.pop("checksum")

        uploaded_at = datetime.datetime.fromisoformat(d.pop("uploaded_at"))

        beta_feedback_attachment = cls(
            id=id,
            feedback=feedback,
            uploaded_by=uploaded_by,
            file_name=file_name,
            content_type=content_type,
            file_size=file_size,
            checksum=checksum,
            uploaded_at=uploaded_at,
        )

        beta_feedback_attachment.additional_properties = d
        return beta_feedback_attachment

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
