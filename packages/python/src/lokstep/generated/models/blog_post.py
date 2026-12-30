from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.blog_status_enum import BlogStatusEnum, check_blog_status_enum
from ..models.rich_text_format_enum import RichTextFormatEnum, check_rich_text_format_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.category_reference import CategoryReference


T = TypeVar("T", bound="BlogPost")


@_attrs_define
class BlogPost:
    """An entry takes only a category of its own app.

    Attributes:
        id (UUID):
        app (UUID):
        title (str):
        tagline (str):
        content (str):
        rendered_html (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        category (CategoryReference | None | Unset):
        content_format (RichTextFormatEnum | Unset): * `markdown` - Markdown
            * `html` - HTML
        image_link (None | str | Unset):
        author (int | None | Unset): The person who creates the post, unless another one is sent.
        author_name (str | Unset): Their name, or else the email address of a member of the organization.
        blog_status (BlogStatusEnum | Unset): * `draft` - Draft
            * `published` - Published
            * `archived` - Archived
    """

    id: UUID
    app: UUID
    title: str
    tagline: str
    content: str
    rendered_html: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    category: CategoryReference | None | Unset = UNSET
    content_format: RichTextFormatEnum | Unset = UNSET
    image_link: None | str | Unset = UNSET
    author: int | None | Unset = UNSET
    author_name: str | Unset = UNSET
    blog_status: BlogStatusEnum | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.category_reference import CategoryReference  # noqa: PLC0415

        id = str(self.id)

        app = str(self.app)

        title = self.title

        tagline = self.tagline

        content = self.content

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

        content_format: str | Unset = UNSET
        if not isinstance(self.content_format, Unset):
            content_format = self.content_format

        image_link: None | str | Unset
        if isinstance(self.image_link, Unset):
            image_link = UNSET
        else:
            image_link = self.image_link

        author: int | None | Unset
        if isinstance(self.author, Unset):
            author = UNSET
        else:
            author = self.author

        author_name = self.author_name

        blog_status: str | Unset = UNSET
        if not isinstance(self.blog_status, Unset):
            blog_status = self.blog_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "title": title,
                "tagline": tagline,
                "content": content,
                "rendered_html": rendered_html,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if category is not UNSET:
            field_dict["category"] = category
        if content_format is not UNSET:
            field_dict["content_format"] = content_format
        if image_link is not UNSET:
            field_dict["image_link"] = image_link
        if author is not UNSET:
            field_dict["author"] = author
        if author_name is not UNSET:
            field_dict["author_name"] = author_name
        if blog_status is not UNSET:
            field_dict["blog_status"] = blog_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.category_reference import CategoryReference  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        title = d.pop("title")

        tagline = d.pop("tagline")

        content = d.pop("content")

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

        _content_format = d.pop("content_format", UNSET)
        content_format: RichTextFormatEnum | Unset
        if isinstance(_content_format, Unset):
            content_format = UNSET
        else:
            content_format = check_rich_text_format_enum(_content_format)

        def _parse_image_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_link = _parse_image_link(d.pop("image_link", UNSET))

        def _parse_author(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        author = _parse_author(d.pop("author", UNSET))

        author_name = d.pop("author_name", UNSET)

        _blog_status = d.pop("blog_status", UNSET)
        blog_status: BlogStatusEnum | Unset
        if isinstance(_blog_status, Unset):
            blog_status = UNSET
        else:
            blog_status = check_blog_status_enum(_blog_status)

        blog_post = cls(
            id=id,
            app=app,
            title=title,
            tagline=tagline,
            content=content,
            rendered_html=rendered_html,
            created_at=created_at,
            updated_at=updated_at,
            category=category,
            content_format=content_format,
            image_link=image_link,
            author=author,
            author_name=author_name,
            blog_status=blog_status,
        )

        blog_post.additional_properties = d
        return blog_post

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
