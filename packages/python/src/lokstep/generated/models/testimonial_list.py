from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rating_enum import RatingEnum, check_rating_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.embedded_user import EmbeddedUser


T = TypeVar("T", bound="TestimonialList")


@_attrs_define
class TestimonialList:
    """
    Attributes:
        id (UUID):
        app (Any): The id of the related record, or an object describing it when the caller may see it.
        title (str):
        content (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        publish_allowed (bool):
        user (EmbeddedUser | None | Unset):
        rating (RatingEnum | Unset): * `1` - 1
            * `2` - 2
            * `3` - 3
            * `4` - 4
            * `5` - 5
        is_approved (bool | Unset):
        is_anonymous (bool | Unset):
    """

    id: UUID
    app: Any
    title: str
    content: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    publish_allowed: bool
    user: EmbeddedUser | None | Unset = UNSET
    rating: RatingEnum | Unset = UNSET
    is_approved: bool | Unset = UNSET
    is_anonymous: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.embedded_user import EmbeddedUser  # noqa: PLC0415

        id = str(self.id)

        app = self.app

        title = self.title

        content = self.content

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        publish_allowed = self.publish_allowed

        user: dict[str, Any] | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        elif isinstance(self.user, EmbeddedUser):
            user = self.user.to_dict()
        else:
            user = self.user

        rating: int | Unset = UNSET
        if not isinstance(self.rating, Unset):
            rating = self.rating

        is_approved = self.is_approved

        is_anonymous = self.is_anonymous

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "title": title,
                "content": content,
                "created_at": created_at,
                "updated_at": updated_at,
                "publish_allowed": publish_allowed,
            }
        )
        if user is not UNSET:
            field_dict["user"] = user
        if rating is not UNSET:
            field_dict["rating"] = rating
        if is_approved is not UNSET:
            field_dict["is_approved"] = is_approved
        if is_anonymous is not UNSET:
            field_dict["is_anonymous"] = is_anonymous

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.embedded_user import EmbeddedUser  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = d.pop("app")

        title = d.pop("title")

        content = d.pop("content")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        publish_allowed = d.pop("publish_allowed")

        def _parse_user(data: object) -> EmbeddedUser | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                user_type_1 = EmbeddedUser.from_dict(data)

                return user_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmbeddedUser | None | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        _rating = d.pop("rating", UNSET)
        rating: RatingEnum | Unset
        if isinstance(_rating, Unset):
            rating = UNSET
        else:
            rating = check_rating_enum(_rating)

        is_approved = d.pop("is_approved", UNSET)

        is_anonymous = d.pop("is_anonymous", UNSET)

        testimonial_list = cls(
            id=id,
            app=app,
            title=title,
            content=content,
            created_at=created_at,
            updated_at=updated_at,
            publish_allowed=publish_allowed,
            user=user,
            rating=rating,
            is_approved=is_approved,
            is_anonymous=is_anonymous,
        )

        testimonial_list.additional_properties = d
        return testimonial_list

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
