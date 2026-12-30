from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.home_releases import HomeReleases


T = TypeVar("T", bound="HomeApp")


@_attrs_define
class HomeApp:
    """
    Attributes:
        id (UUID):
        name (str):
        slug (str):
        organization_name (str):
        organization_slug (str):
        logo_url (str):
        active_licenses (int | None): Null when you can't see the app's licenses.
        releases (HomeReleases):
    """

    id: UUID
    name: str
    slug: str
    organization_name: str
    organization_slug: str
    logo_url: str
    active_licenses: int | None
    releases: HomeReleases
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        slug = self.slug

        organization_name = self.organization_name

        organization_slug = self.organization_slug

        logo_url = self.logo_url

        active_licenses: int | None
        active_licenses = self.active_licenses

        releases = self.releases.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "organization_name": organization_name,
                "organization_slug": organization_slug,
                "logo_url": logo_url,
                "active_licenses": active_licenses,
                "releases": releases,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.home_releases import HomeReleases  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        slug = d.pop("slug")

        organization_name = d.pop("organization_name")

        organization_slug = d.pop("organization_slug")

        logo_url = d.pop("logo_url")

        def _parse_active_licenses(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        active_licenses = _parse_active_licenses(d.pop("active_licenses"))

        releases = HomeReleases.from_dict(d.pop("releases"))

        home_app = cls(
            id=id,
            name=name,
            slug=slug,
            organization_name=organization_name,
            organization_slug=organization_slug,
            logo_url=logo_url,
            active_licenses=active_licenses,
            releases=releases,
        )

        home_app.additional_properties = d
        return home_app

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
