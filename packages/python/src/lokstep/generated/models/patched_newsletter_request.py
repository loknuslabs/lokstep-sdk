from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.rich_text_format_enum import check_rich_text_format_enum
from ..models.rich_text_format_enum import RichTextFormatEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID


T = TypeVar("T", bound="PatchedNewsletterRequest")


@_attrs_define
class PatchedNewsletterRequest:
    """Stores markdown source or sanitized HTML, and exposes rendered HTML.

    Attributes:
        app (UUID | Unset):
        title (str | Unset):
        subtitle (str | Unset):
        content (str | Unset):
        content_format (RichTextFormatEnum | Unset): * `markdown` - Markdown
            * `html` - HTML
        draft (bool | Unset):
        sent (bool | Unset):
    """

    app: UUID | Unset = UNSET
    title: str | Unset = UNSET
    subtitle: str | Unset = UNSET
    content: str | Unset = UNSET
    content_format: RichTextFormatEnum | Unset = UNSET
    draft: bool | Unset = UNSET
    sent: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        title = self.title

        subtitle = self.subtitle

        content = self.content

        content_format: str | Unset = UNSET
        if not isinstance(self.content_format, Unset):
            content_format = self.content_format

        draft = self.draft

        sent = self.sent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if title is not UNSET:
            field_dict["title"] = title
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if content is not UNSET:
            field_dict["content"] = content
        if content_format is not UNSET:
            field_dict["content_format"] = content_format
        if draft is not UNSET:
            field_dict["draft"] = draft
        if sent is not UNSET:
            field_dict["sent"] = sent

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.title, Unset):
            files.append(("title", (None, str(self.title).encode(), "text/plain")))

        if not isinstance(self.subtitle, Unset):
            files.append(("subtitle", (None, str(self.subtitle).encode(), "text/plain")))

        if not isinstance(self.content, Unset):
            files.append(("content", (None, str(self.content).encode(), "text/plain")))

        if not isinstance(self.content_format, Unset):
            files.append(
                ("content_format", (None, str(self.content_format).encode(), "text/plain"))
            )

        if not isinstance(self.draft, Unset):
            files.append(("draft", (None, str(self.draft).encode(), "text/plain")))

        if not isinstance(self.sent, Unset):
            files.append(("sent", (None, str(self.sent).encode(), "text/plain")))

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

        title = d.pop("title", UNSET)

        subtitle = d.pop("subtitle", UNSET)

        content = d.pop("content", UNSET)

        _content_format = d.pop("content_format", UNSET)
        content_format: RichTextFormatEnum | Unset
        if isinstance(_content_format, Unset):
            content_format = UNSET
        else:
            content_format = check_rich_text_format_enum(_content_format)

        draft = d.pop("draft", UNSET)

        sent = d.pop("sent", UNSET)

        patched_newsletter_request = cls(
            app=app,
            title=title,
            subtitle=subtitle,
            content=content,
            content_format=content_format,
            draft=draft,
            sent=sent,
        )

        patched_newsletter_request.additional_properties = d
        return patched_newsletter_request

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
