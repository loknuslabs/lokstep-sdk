from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rich_text_format_enum import RichTextFormatEnum, check_rich_text_format_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.category_reference import CategoryReference


T = TypeVar("T", bound="FAQ")


@_attrs_define
class FAQ:
    """An entry takes only a category of its own app.

    Attributes:
        id (UUID):
        app (UUID):
        question (str):
        answer (str):
        rendered_html (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        category (CategoryReference | None | Unset):
        answer_format (RichTextFormatEnum | Unset): * `markdown` - Markdown
            * `html` - HTML
        sort_order (int | Unset):
        is_published (bool | Unset):
    """

    id: UUID
    app: UUID
    question: str
    answer: str
    rendered_html: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    category: CategoryReference | None | Unset = UNSET
    answer_format: RichTextFormatEnum | Unset = UNSET
    sort_order: int | Unset = UNSET
    is_published: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.category_reference import CategoryReference  # noqa: PLC0415

        id = str(self.id)

        app = str(self.app)

        question = self.question

        answer = self.answer

        rendered_html = self.rendered_html

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        category: dict[str, Any] | None | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        elif isinstance(self.category, CategoryReference):
            category = self.category.to_dict()
        else:
            category = self.category

        answer_format: str | Unset = UNSET
        if not isinstance(self.answer_format, Unset):
            answer_format = self.answer_format

        sort_order = self.sort_order

        is_published = self.is_published

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "question": question,
                "answer": answer,
                "rendered_html": rendered_html,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if category is not UNSET:
            field_dict["category"] = category
        if answer_format is not UNSET:
            field_dict["answer_format"] = answer_format
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order
        if is_published is not UNSET:
            field_dict["is_published"] = is_published

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.category_reference import CategoryReference  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        question = d.pop("question")

        answer = d.pop("answer")

        rendered_html = d.pop("rendered_html")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_category(data: object) -> CategoryReference | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                category_type_1 = CategoryReference.from_dict(data)

                return category_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CategoryReference | None | Unset, data)

        category = _parse_category(d.pop("category", UNSET))

        _answer_format = d.pop("answer_format", UNSET)
        answer_format: RichTextFormatEnum | Unset
        if isinstance(_answer_format, Unset):
            answer_format = UNSET
        else:
            answer_format = check_rich_text_format_enum(_answer_format)

        sort_order = d.pop("sort_order", UNSET)

        is_published = d.pop("is_published", UNSET)

        faq = cls(
            id=id,
            app=app,
            question=question,
            answer=answer,
            rendered_html=rendered_html,
            created_at=created_at,
            updated_at=updated_at,
            category=category,
            answer_format=answer_format,
            sort_order=sort_order,
            is_published=is_published,
        )

        faq.additional_properties = d
        return faq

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
