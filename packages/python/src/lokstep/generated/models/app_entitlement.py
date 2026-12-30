from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_entitlement_role_enum import (
    AppEntitlementRoleEnum,
    check_app_entitlement_role_enum,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.entitlement_access import EntitlementAccess


T = TypeVar("T", bound="AppEntitlement")


@_attrs_define
class AppEntitlement:
    """
    Attributes:
        id (UUID):
        name (str):
        role (AppEntitlementRoleEnum | None):
        capabilities (list[str]):
        access (EntitlementAccess):
        slug (str | Unset): Only with `details=true`.
        former_slugs (list[str] | Unset): Slugs from before a rename, for old links. Only with `details=true`.
        logo_url (str | Unset): Only with `details=true`.
    """

    id: UUID
    name: str
    role: AppEntitlementRoleEnum | None
    capabilities: list[str]
    access: EntitlementAccess
    slug: str | Unset = UNSET
    former_slugs: list[str] | Unset = UNSET
    logo_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        role: None | str
        if isinstance(self.role, str):
            role = self.role
        else:
            role = self.role

        capabilities = self.capabilities

        access = self.access.to_dict()

        slug = self.slug

        former_slugs: list[str] | Unset = UNSET
        if not isinstance(self.former_slugs, Unset):
            former_slugs = self.former_slugs

        logo_url = self.logo_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "role": role,
                "capabilities": capabilities,
                "access": access,
            }
        )
        if slug is not UNSET:
            field_dict["slug"] = slug
        if former_slugs is not UNSET:
            field_dict["former_slugs"] = former_slugs
        if logo_url is not UNSET:
            field_dict["logo_url"] = logo_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.entitlement_access import EntitlementAccess  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        def _parse_role(data: object) -> AppEntitlementRoleEnum | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                role_type_0 = check_app_entitlement_role_enum(data)

                return role_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AppEntitlementRoleEnum | None, data)

        role = _parse_role(d.pop("role"))

        capabilities = cast(list[str], d.pop("capabilities"))

        access = EntitlementAccess.from_dict(d.pop("access"))

        slug = d.pop("slug", UNSET)

        former_slugs = cast(list[str], d.pop("former_slugs", UNSET))

        logo_url = d.pop("logo_url", UNSET)

        app_entitlement = cls(
            id=id,
            name=name,
            role=role,
            capabilities=capabilities,
            access=access,
            slug=slug,
            former_slugs=former_slugs,
            logo_url=logo_url,
        )

        app_entitlement.additional_properties = d
        return app_entitlement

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
