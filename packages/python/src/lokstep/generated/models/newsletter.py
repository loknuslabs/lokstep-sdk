from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rich_text_format_enum import RichTextFormatEnum, check_rich_text_format_enum
from ..types import UNSET, Unset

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
        sent_at (datetime.datetime | None | Unset):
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
    sent_at: datetime.datetime | None | Unset = UNSET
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

        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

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
        if sent_at is not UNSET:
            field_dict["sent_at"] = sent_at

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

        def _parse_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sent_at = _parse_sent_at(d.pop("sent_at", UNSET))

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
            sent_at=sent_at,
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
