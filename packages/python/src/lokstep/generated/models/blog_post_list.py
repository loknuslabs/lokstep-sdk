from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.blog_status_enum import BlogStatusEnum, check_blog_status_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.category_reference import CategoryReference


T = TypeVar("T", bound="BlogPostList")


@_attrs_define
class BlogPostList:
    """
    Attributes:
        id (UUID):
        app (UUID):
        title (str):
        tagline (str):
        image_link (None | str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        blog_status (BlogStatusEnum): * `draft` - Draft
            * `published` - Published
            * `archived` - Archived
        category (CategoryReference | None | Unset):
        author_name (str | Unset): Their name, or else the email address of a member of the organization.
    """

    id: UUID
    app: UUID
    title: str
    tagline: str
    image_link: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    blog_status: BlogStatusEnum
    category: CategoryReference | None | Unset = UNSET
    author_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.category_reference import CategoryReference  # noqa: PLC0415

        id = str(self.id)

        app = str(self.app)

        title = self.title

        tagline = self.tagline

        image_link: None | str
        image_link = self.image_link

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        blog_status: str = self.blog_status

        category: dict[str, Any] | None | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        elif isinstance(self.category, CategoryReference):
            category = self.category.to_dict()
        else:
            category = self.category

        author_name = self.author_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "title": title,
                "tagline": tagline,
                "image_link": image_link,
                "created_at": created_at,
                "updated_at": updated_at,
                "blog_status": blog_status,
            }
        )
        if category is not UNSET:
            field_dict["category"] = category
        if author_name is not UNSET:
            field_dict["author_name"] = author_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.category_reference import CategoryReference  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        title = d.pop("title")

        tagline = d.pop("tagline")

        def _parse_image_link(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        image_link = _parse_image_link(d.pop("image_link"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        blog_status = check_blog_status_enum(d.pop("blog_status"))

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

        author_name = d.pop("author_name", UNSET)

        blog_post_list = cls(
            id=id,
            app=app,
            title=title,
            tagline=tagline,
            image_link=image_link,
            created_at=created_at,
            updated_at=updated_at,
            blog_status=blog_status,
            category=category,
            author_name=author_name,
        )

        blog_post_list.additional_properties = d
        return blog_post_list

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
