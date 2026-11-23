from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.blank_enum import BlankEnum, check_blank_enum
from ..models.category_enum import CategoryEnum, check_category_enum
from ..models.registration_mode_enum import RegistrationModeEnum, check_registration_mode_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_link import AppLink


T = TypeVar("T", bound="App")


@_attrs_define
class App:
    """
    Attributes:
        id (UUID):
        organization (UUID):
        name (str):
        slug (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        description (str | Unset):
        tagline (str | Unset):
        logo_url (str | Unset):
        website_url (str | Unset):
        category (BlankEnum | CategoryEnum | Unset):
        links (list[AppLink] | Unset):
        is_active (bool | Unset):
        is_public (bool | Unset):
        registration_mode (RegistrationModeEnum | Unset): * `private` - Private (registration closed)
            * `beta` - Beta (invitation required)
            * `public` - Public (open registration)
    """

    id: UUID
    organization: UUID
    name: str
    slug: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    description: str | Unset = UNSET
    tagline: str | Unset = UNSET
    logo_url: str | Unset = UNSET
    website_url: str | Unset = UNSET
    category: BlankEnum | CategoryEnum | Unset = UNSET
    links: list[AppLink] | Unset = UNSET
    is_active: bool | Unset = UNSET
    is_public: bool | Unset = UNSET
    registration_mode: RegistrationModeEnum | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        organization = str(self.organization)

        name = self.name

        slug = self.slug

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        description = self.description

        tagline = self.tagline

        logo_url = self.logo_url

        website_url = self.website_url

        category: str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        elif isinstance(self.category, str):
            category = self.category
        else:
            category = self.category

        links: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.links, Unset):
            links = []
            for links_item_data in self.links:
                links_item = links_item_data.to_dict()
                links.append(links_item)

        is_active = self.is_active

        is_public = self.is_public

        registration_mode: str | Unset = UNSET
        if not isinstance(self.registration_mode, Unset):
            registration_mode = self.registration_mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization": organization,
                "name": name,
                "slug": slug,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if tagline is not UNSET:
            field_dict["tagline"] = tagline
        if logo_url is not UNSET:
            field_dict["logo_url"] = logo_url
        if website_url is not UNSET:
            field_dict["website_url"] = website_url
        if category is not UNSET:
            field_dict["category"] = category
        if links is not UNSET:
            field_dict["links"] = links
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if is_public is not UNSET:
            field_dict["is_public"] = is_public
        if registration_mode is not UNSET:
            field_dict["registration_mode"] = registration_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_link import AppLink  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        organization = UUID(d.pop("organization"))

        name = d.pop("name")

        slug = d.pop("slug")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        description = d.pop("description", UNSET)

        tagline = d.pop("tagline", UNSET)

        logo_url = d.pop("logo_url", UNSET)

        website_url = d.pop("website_url", UNSET)

        def _parse_category(data: object) -> BlankEnum | CategoryEnum | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                category_type_0 = check_category_enum(data)

                return category_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, str):
                raise TypeError()
            category_type_1 = check_blank_enum(data)

            return category_type_1

        category = _parse_category(d.pop("category", UNSET))

        _links = d.pop("links", UNSET)
        links: list[AppLink] | Unset = UNSET
        if _links is not UNSET:
            links = []
            for links_item_data in _links:
                links_item = AppLink.from_dict(links_item_data)

                links.append(links_item)

        is_active = d.pop("is_active", UNSET)

        is_public = d.pop("is_public", UNSET)

        _registration_mode = d.pop("registration_mode", UNSET)
        registration_mode: RegistrationModeEnum | Unset
        if isinstance(_registration_mode, Unset):
            registration_mode = UNSET
        else:
            registration_mode = check_registration_mode_enum(_registration_mode)

        app = cls(
            id=id,
            organization=organization,
            name=name,
            slug=slug,
            created_at=created_at,
            updated_at=updated_at,
            description=description,
            tagline=tagline,
            logo_url=logo_url,
            website_url=website_url,
            category=category,
            links=links,
            is_active=is_active,
            is_public=is_public,
            registration_mode=registration_mode,
        )

        app.additional_properties = d
        return app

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
