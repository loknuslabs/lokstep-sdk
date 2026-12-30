from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.rich_text_format_enum import RichTextFormatEnum, check_rich_text_format_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedFAQRequest")


@_attrs_define
class PatchedFAQRequest:
    """An entry takes only a category of its own app.

    Attributes:
        app (UUID | Unset):
        category (None | Unset | UUID):
        question (str | Unset):
        answer (str | Unset):
        answer_format (RichTextFormatEnum | Unset): * `markdown` - Markdown
            * `html` - HTML
        sort_order (int | Unset):
        is_published (bool | Unset):
    """

    app: UUID | Unset = UNSET
    category: None | Unset | UUID = UNSET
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

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        elif isinstance(self.category, UUID):
            category = str(self.category)
        else:
            category = self.category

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
        if category is not UNSET:
            field_dict["category"] = category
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

        if not isinstance(self.category, Unset):
            if isinstance(self.category, UUID):
                files.append(("category", (None, str(self.category), "text/plain")))
            else:
                files.append(("category", (None, str(self.category).encode(), "text/plain")))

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

        def _parse_category(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                category_type_0 = UUID(data)

                return category_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        category = _parse_category(d.pop("category", UNSET))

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
            category=category,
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
