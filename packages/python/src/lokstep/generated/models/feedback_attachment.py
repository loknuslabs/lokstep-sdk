from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.embedded_user import EmbeddedUser


T = TypeVar("T", bound="FeedbackAttachment")


@_attrs_define
class FeedbackAttachment:
    """
    Attributes:
        id (UUID):
        file (str):
        filename (str):
        content_type (str):
        created_at (datetime.datetime):
        feedback_item (Any | Unset): The id of the related record, or an object describing it when the caller may see
            it.
        support_ticket (Any | Unset): The id of the related record, or an object describing it when the caller may see
            it.
        feature_request (Any | Unset): The id of the related record, or an object describing it when the caller may see
            it.
        uploaded_by (EmbeddedUser | None | Unset):
    """

    id: UUID
    file: str
    filename: str
    content_type: str
    created_at: datetime.datetime
    feedback_item: Any | Unset = UNSET
    support_ticket: Any | Unset = UNSET
    feature_request: Any | Unset = UNSET
    uploaded_by: EmbeddedUser | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.embedded_user import EmbeddedUser  # noqa: PLC0415

        id = str(self.id)

        file = self.file

        filename = self.filename

        content_type = self.content_type

        created_at = self.created_at.isoformat()

        feedback_item = self.feedback_item

        support_ticket = self.support_ticket

        feature_request = self.feature_request

        uploaded_by: dict[str, Any] | None | Unset
        if isinstance(self.uploaded_by, Unset):
            uploaded_by = UNSET
        elif isinstance(self.uploaded_by, EmbeddedUser):
            uploaded_by = self.uploaded_by.to_dict()
        else:
            uploaded_by = self.uploaded_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "file": file,
                "filename": filename,
                "content_type": content_type,
                "created_at": created_at,
            }
        )
        if feedback_item is not UNSET:
            field_dict["feedback_item"] = feedback_item
        if support_ticket is not UNSET:
            field_dict["support_ticket"] = support_ticket
        if feature_request is not UNSET:
            field_dict["feature_request"] = feature_request
        if uploaded_by is not UNSET:
            field_dict["uploaded_by"] = uploaded_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.embedded_user import EmbeddedUser  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        file = d.pop("file")

        filename = d.pop("filename")

        content_type = d.pop("content_type")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        feedback_item = d.pop("feedback_item", UNSET)

        support_ticket = d.pop("support_ticket", UNSET)

        feature_request = d.pop("feature_request", UNSET)

        def _parse_uploaded_by(data: object) -> EmbeddedUser | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                uploaded_by_type_1 = EmbeddedUser.from_dict(data)

                return uploaded_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmbeddedUser | None | Unset, data)

        uploaded_by = _parse_uploaded_by(d.pop("uploaded_by", UNSET))

        feedback_attachment = cls(
            id=id,
            file=file,
            filename=filename,
            content_type=content_type,
            created_at=created_at,
            feedback_item=feedback_item,
            support_ticket=support_ticket,
            feature_request=feature_request,
            uploaded_by=uploaded_by,
        )

        feedback_attachment.additional_properties = d
        return feedback_attachment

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
