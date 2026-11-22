from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rich_text_format_enum import check_rich_text_format_enum
from ..models.rich_text_format_enum import RichTextFormatEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="Newsletter")


@_attrs_define
class Newsletter:
    """Stores markdown source or sanitized HTML, and exposes rendered HTML.

    Attributes:
        id (UUID):
        app (UUID):
        title (str):
        subtitle (str):
        content (str):
        rendered_html (str):
        created (datetime.datetime):
        updated (datetime.datetime):
        content_format (RichTextFormatEnum | Unset): * `markdown` - Markdown
            * `html` - HTML
        draft (bool | Unset):
        sent (bool | Unset):
    """

    id: UUID
    app: UUID
    title: str
    subtitle: str
    content: str
    rendered_html: str
    created: datetime.datetime
    updated: datetime.datetime
    content_format: RichTextFormatEnum | Unset = UNSET
    draft: bool | Unset = UNSET
    sent: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        title = self.title

        subtitle = self.subtitle

        content = self.content

        rendered_html = self.rendered_html

        created = self.created.isoformat()

        updated = self.updated.isoformat()

        content_format: str | Unset = UNSET
        if not isinstance(self.content_format, Unset):
            content_format = self.content_format

        draft = self.draft

        sent = self.sent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "title": title,
                "subtitle": subtitle,
                "content": content,
                "rendered_html": rendered_html,
                "created": created,
                "updated": updated,
            }
        )
        if content_format is not UNSET:
            field_dict["content_format"] = content_format
        if draft is not UNSET:
            field_dict["draft"] = draft
        if sent is not UNSET:
            field_dict["sent"] = sent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        title = d.pop("title")

        subtitle = d.pop("subtitle")

        content = d.pop("content")

        rendered_html = d.pop("rendered_html")

        created = datetime.datetime.fromisoformat(d.pop("created"))

        updated = datetime.datetime.fromisoformat(d.pop("updated"))

        _content_format = d.pop("content_format", UNSET)
        content_format: RichTextFormatEnum | Unset
        if isinstance(_content_format, Unset):
            content_format = UNSET
        else:
            content_format = check_rich_text_format_enum(_content_format)

        draft = d.pop("draft", UNSET)

        sent = d.pop("sent", UNSET)

        newsletter = cls(
            id=id,
            app=app,
            title=title,
            subtitle=subtitle,
            content=content,
            rendered_html=rendered_html,
            created=created,
            updated=updated,
            content_format=content_format,
            draft=draft,
            sent=sent,
        )

        newsletter.additional_properties = d
        return newsletter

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
