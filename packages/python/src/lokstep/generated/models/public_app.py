from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.blank_enum import BlankEnum, check_blank_enum
from ..models.category_enum import CategoryEnum, check_category_enum
from ..models.registration_mode_enum import RegistrationModeEnum, check_registration_mode_enum

if TYPE_CHECKING:
    from ..models.app_link import AppLink
    from ..models.public_build_download import PublicBuildDownload
    from ..models.public_organization import PublicOrganization


T = TypeVar("T", bound="PublicApp")


@_attrs_define
class PublicApp:
    """
    Attributes:
        id (UUID):
        name (str):
        slug (str):
        tagline (str):
        description (str):
        logo_url (str):
        website_url (str):
        category (BlankEnum | CategoryEnum):
        links (list[AppLink]):
        downloads (list[PublicBuildDownload]):
        free_trial_days (int | None):
        registration_mode (RegistrationModeEnum): * `private` - Private (registration closed)
            * `beta` - Beta (invitation required)
            * `public` - Public (open registration)
        organization (PublicOrganization):
    """

    id: UUID
    name: str
    slug: str
    tagline: str
    description: str
    logo_url: str
    website_url: str
    category: BlankEnum | CategoryEnum
    links: list[AppLink]
    downloads: list[PublicBuildDownload]
    free_trial_days: int | None
    registration_mode: RegistrationModeEnum
    organization: PublicOrganization
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        slug = self.slug

        tagline = self.tagline

        description = self.description

        logo_url = self.logo_url

        website_url = self.website_url

        category: str
        if isinstance(self.category, str):
            category = self.category
        else:
            category = self.category

        links = []
        for links_item_data in self.links:
            links_item = links_item_data.to_dict()
            links.append(links_item)

        downloads = []
        for downloads_item_data in self.downloads:
            downloads_item = downloads_item_data.to_dict()
            downloads.append(downloads_item)

        free_trial_days: int | None
        free_trial_days = self.free_trial_days

        registration_mode: str = self.registration_mode

        organization = self.organization.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "tagline": tagline,
                "description": description,
                "logo_url": logo_url,
                "website_url": website_url,
                "category": category,
                "links": links,
                "downloads": downloads,
                "free_trial_days": free_trial_days,
                "registration_mode": registration_mode,
                "organization": organization,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_link import AppLink  # noqa: PLC0415
        from ..models.public_build_download import PublicBuildDownload  # noqa: PLC0415
        from ..models.public_organization import PublicOrganization  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        slug = d.pop("slug")

        tagline = d.pop("tagline")

        description = d.pop("description")

        logo_url = d.pop("logo_url")

        website_url = d.pop("website_url")

        def _parse_category(data: object) -> BlankEnum | CategoryEnum:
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

        category = _parse_category(d.pop("category"))

        links = []
        _links = d.pop("links")
        for links_item_data in _links:
            links_item = AppLink.from_dict(links_item_data)

            links.append(links_item)

        downloads = []
        _downloads = d.pop("downloads")
        for downloads_item_data in _downloads:
            downloads_item = PublicBuildDownload.from_dict(downloads_item_data)

            downloads.append(downloads_item)

        def _parse_free_trial_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        free_trial_days = _parse_free_trial_days(d.pop("free_trial_days"))

        registration_mode = check_registration_mode_enum(d.pop("registration_mode"))

        organization = PublicOrganization.from_dict(d.pop("organization"))

        public_app = cls(
            id=id,
            name=name,
            slug=slug,
            tagline=tagline,
            description=description,
            logo_url=logo_url,
            website_url=website_url,
            category=category,
            links=links,
            downloads=downloads,
            free_trial_days=free_trial_days,
            registration_mode=registration_mode,
            organization=organization,
        )

        public_app.additional_properties = d
        return public_app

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
