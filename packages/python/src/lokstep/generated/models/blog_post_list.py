from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.blog_status_enum import BlogStatusEnum
from ..models.blog_status_enum import check_blog_status_enum
from typing import cast
from uuid import UUID
import datetime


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
    """

    id: UUID
    app: UUID
    title: str
    tagline: str
    image_link: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    blog_status: BlogStatusEnum
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        title = self.title

        tagline = self.tagline

        image_link: None | str
        image_link = self.image_link

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        blog_status: str = self.blog_status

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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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

        blog_post_list = cls(
            id=id,
            app=app,
            title=title,
            tagline=tagline,
            image_link=image_link,
            created_at=created_at,
            updated_at=updated_at,
            blog_status=blog_status,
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
