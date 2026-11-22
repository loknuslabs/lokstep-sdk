from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.rating_enum import check_rating_enum
from ..models.rating_enum import RatingEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID


T = TypeVar("T", bound="PatchedTestimonialRequest")


@_attrs_define
class PatchedTestimonialRequest:
    """
    Attributes:
        app (UUID | Unset):
        title (str | Unset):
        user (int | None | Unset):
        content (str | Unset):
        rating (RatingEnum | Unset): * `1` - 1
            * `2` - 2
            * `3` - 3
            * `4` - 4
            * `5` - 5
        is_approved (bool | Unset):
        is_anonymous (bool | Unset):
    """

    app: UUID | Unset = UNSET
    title: str | Unset = UNSET
    user: int | None | Unset = UNSET
    content: str | Unset = UNSET
    rating: RatingEnum | Unset = UNSET
    is_approved: bool | Unset = UNSET
    is_anonymous: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        title = self.title

        user: int | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        content = self.content

        rating: int | Unset = UNSET
        if not isinstance(self.rating, Unset):
            rating = self.rating

        is_approved = self.is_approved

        is_anonymous = self.is_anonymous

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if title is not UNSET:
            field_dict["title"] = title
        if user is not UNSET:
            field_dict["user"] = user
        if content is not UNSET:
            field_dict["content"] = content
        if rating is not UNSET:
            field_dict["rating"] = rating
        if is_approved is not UNSET:
            field_dict["is_approved"] = is_approved
        if is_anonymous is not UNSET:
            field_dict["is_anonymous"] = is_anonymous

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.title, Unset):
            files.append(("title", (None, str(self.title).encode(), "text/plain")))

        if not isinstance(self.user, Unset):
            if isinstance(self.user, int):
                files.append(("user", (None, str(self.user).encode(), "text/plain")))
            else:
                files.append(("user", (None, str(self.user).encode(), "text/plain")))

        if not isinstance(self.content, Unset):
            files.append(("content", (None, str(self.content).encode(), "text/plain")))

        if not isinstance(self.rating, Unset):
            files.append(("rating", (None, str(self.rating).encode(), "text/plain")))

        if not isinstance(self.is_approved, Unset):
            files.append(("is_approved", (None, str(self.is_approved).encode(), "text/plain")))

        if not isinstance(self.is_anonymous, Unset):
            files.append(("is_anonymous", (None, str(self.is_anonymous).encode(), "text/plain")))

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

        def _parse_user(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        content = d.pop("content", UNSET)

        _rating = d.pop("rating", UNSET)
        rating: RatingEnum | Unset
        if isinstance(_rating, Unset):
            rating = UNSET
        else:
            rating = check_rating_enum(_rating)

        is_approved = d.pop("is_approved", UNSET)

        is_anonymous = d.pop("is_anonymous", UNSET)

        patched_testimonial_request = cls(
            app=app,
            title=title,
            user=user,
            content=content,
            rating=rating,
            is_approved=is_approved,
            is_anonymous=is_anonymous,
        )

        patched_testimonial_request.additional_properties = d
        return patched_testimonial_request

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
