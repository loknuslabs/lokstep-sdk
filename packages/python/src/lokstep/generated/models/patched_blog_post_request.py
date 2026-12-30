from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.blog_status_enum import BlogStatusEnum, check_blog_status_enum
from ..models.rich_text_format_enum import RichTextFormatEnum, check_rich_text_format_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedBlogPostRequest")


@_attrs_define
class PatchedBlogPostRequest:
    """An entry takes only a category of its own app.

    Attributes:
        app (UUID | Unset):
        category (None | Unset | UUID):
        title (str | Unset):
        tagline (str | Unset):
        content (str | Unset):
        content_format (RichTextFormatEnum | Unset): * `markdown` - Markdown
            * `html` - HTML
        image_link (None | str | Unset):
        author (int | None | Unset): The person who creates the post, unless another one is sent.
        blog_status (BlogStatusEnum | Unset): * `draft` - Draft
            * `published` - Published
            * `archived` - Archived
    """

    app: UUID | Unset = UNSET
    category: None | Unset | UUID = UNSET
    title: str | Unset = UNSET
    tagline: str | Unset = UNSET
    content: str | Unset = UNSET
    content_format: RichTextFormatEnum | Unset = UNSET
    image_link: None | str | Unset = UNSET
    author: int | None | Unset = UNSET
    blog_status: BlogStatusEnum | Unset = UNSET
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

        title = self.title

        tagline = self.tagline

        content = self.content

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

        blog_status: str | Unset = UNSET
        if not isinstance(self.blog_status, Unset):
            blog_status = self.blog_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if category is not UNSET:
            field_dict["category"] = category
        if title is not UNSET:
            field_dict["title"] = title
        if tagline is not UNSET:
            field_dict["tagline"] = tagline
        if content is not UNSET:
            field_dict["content"] = content
        if content_format is not UNSET:
            field_dict["content_format"] = content_format
        if image_link is not UNSET:
            field_dict["image_link"] = image_link
        if author is not UNSET:
            field_dict["author"] = author
        if blog_status is not UNSET:
            field_dict["blog_status"] = blog_status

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

        if not isinstance(self.title, Unset):
            files.append(("title", (None, str(self.title).encode(), "text/plain")))

        if not isinstance(self.tagline, Unset):
            files.append(("tagline", (None, str(self.tagline).encode(), "text/plain")))

        if not isinstance(self.content, Unset):
            files.append(("content", (None, str(self.content).encode(), "text/plain")))

        if not isinstance(self.content_format, Unset):
            files.append(
                ("content_format", (None, str(self.content_format).encode(), "text/plain"))
            )

        if not isinstance(self.image_link, Unset):
            if isinstance(self.image_link, str):
                files.append(("image_link", (None, str(self.image_link).encode(), "text/plain")))
            else:
                files.append(("image_link", (None, str(self.image_link).encode(), "text/plain")))

        if not isinstance(self.author, Unset):
            if isinstance(self.author, int):
                files.append(("author", (None, str(self.author).encode(), "text/plain")))
            else:
                files.append(("author", (None, str(self.author).encode(), "text/plain")))

        if not isinstance(self.blog_status, Unset):
            files.append(("blog_status", (None, str(self.blog_status).encode(), "text/plain")))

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

        title = d.pop("title", UNSET)

        tagline = d.pop("tagline", UNSET)

        content = d.pop("content", UNSET)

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

        _blog_status = d.pop("blog_status", UNSET)
        blog_status: BlogStatusEnum | Unset
        if isinstance(_blog_status, Unset):
            blog_status = UNSET
        else:
            blog_status = check_blog_status_enum(_blog_status)

        patched_blog_post_request = cls(
            app=app,
            category=category,
            title=title,
            tagline=tagline,
            content=content,
            content_format=content_format,
            image_link=image_link,
            author=author,
            blog_status=blog_status,
        )

        patched_blog_post_request.additional_properties = d
        return patched_blog_post_request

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
