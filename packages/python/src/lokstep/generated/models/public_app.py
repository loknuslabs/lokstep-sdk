from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID

if TYPE_CHECKING:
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
        organization (PublicOrganization):
    """

    id: UUID
    name: str
    slug: str
    tagline: str
    description: str
    logo_url: str
    website_url: str
    organization: PublicOrganization
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.public_organization import PublicOrganization  # noqa: PLC0415

        id = str(self.id)

        name = self.name

        slug = self.slug

        tagline = self.tagline

        description = self.description

        logo_url = self.logo_url

        website_url = self.website_url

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
                "organization": organization,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.public_organization import PublicOrganization  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        slug = d.pop("slug")

        tagline = d.pop("tagline")

        description = d.pop("description")

        logo_url = d.pop("logo_url")

        website_url = d.pop("website_url")

        organization = PublicOrganization.from_dict(d.pop("organization"))

        public_app = cls(
            id=id,
            name=name,
            slug=slug,
            tagline=tagline,
            description=description,
            logo_url=logo_url,
            website_url=website_url,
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
