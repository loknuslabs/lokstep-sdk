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


T = TypeVar("T", bound="PatchedFAQRequest")


@_attrs_define
class PatchedFAQRequest:
    """Stores markdown source or sanitized HTML, and exposes rendered HTML.

    Attributes:
        app (UUID | Unset):
        question (str | Unset):
        answer (str | Unset):
        answer_format (RichTextFormatEnum | Unset): * `markdown` - Markdown
            * `html` - HTML
        sort_order (int | Unset):
        is_published (bool | Unset):
    """

    app: UUID | Unset = UNSET
    question: str | Unset = UNSET
    answer: str | Unset = UNSET
    answer_format: RichTextFormatEnum | Unset = UNSET
    sort_order: int | Unset = UNSET
    is_published: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        question = self.question

        answer = self.answer

        answer_format: str | Unset = UNSET
        if not isinstance(self.answer_format, Unset):
            answer_format = self.answer_format

        sort_order = self.sort_order

        is_published = self.is_published

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if question is not UNSET:
            field_dict["question"] = question
        if answer is not UNSET:
            field_dict["answer"] = answer
        if answer_format is not UNSET:
            field_dict["answer_format"] = answer_format
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order
        if is_published is not UNSET:
            field_dict["is_published"] = is_published

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.question, Unset):
            files.append(("question", (None, str(self.question).encode(), "text/plain")))

        if not isinstance(self.answer, Unset):
            files.append(("answer", (None, str(self.answer).encode(), "text/plain")))

        if not isinstance(self.answer_format, Unset):
            files.append(("answer_format", (None, str(self.answer_format).encode(), "text/plain")))

        if not isinstance(self.sort_order, Unset):
            files.append(("sort_order", (None, str(self.sort_order).encode(), "text/plain")))

        if not isinstance(self.is_published, Unset):
            files.append(("is_published", (None, str(self.is_published).encode(), "text/plain")))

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

        question = d.pop("question", UNSET)

        answer = d.pop("answer", UNSET)

        _answer_format = d.pop("answer_format", UNSET)
        answer_format: RichTextFormatEnum | Unset
        if isinstance(_answer_format, Unset):
            answer_format = UNSET
        else:
            answer_format = check_rich_text_format_enum(_answer_format)

        sort_order = d.pop("sort_order", UNSET)

        is_published = d.pop("is_published", UNSET)

        patched_faq_request = cls(
            app=app,
            question=question,
            answer=answer,
            answer_format=answer_format,
            sort_order=sort_order,
            is_published=is_published,
        )

        patched_faq_request.additional_properties = d
        return patched_faq_request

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
