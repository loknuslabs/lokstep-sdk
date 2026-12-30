from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.organization_entitlement_role_enum import (
    OrganizationEntitlementRoleEnum,
    check_organization_entitlement_role_enum,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_entitlement import AppEntitlement
    from ..models.entitlement_access import EntitlementAccess


T = TypeVar("T", bound="OrganizationEntitlement")


@_attrs_define
class OrganizationEntitlement:
    """
    Attributes:
        id (UUID):
        role (None | OrganizationEntitlementRoleEnum):
        access (EntitlementAccess):
        apps (list[AppEntitlement]):
        name (str | Unset): Only with `details=true`.
        slug (str | Unset): Only with `details=true`.
        former_slugs (list[str] | Unset): Slugs from before a rename, for old links. Only with `details=true`.
        modules (list[str] | Unset): Keys of the modules that are on. Only with `details=true`.
    """

    id: UUID
    role: None | OrganizationEntitlementRoleEnum
    access: EntitlementAccess
    apps: list[AppEntitlement]
    name: str | Unset = UNSET
    slug: str | Unset = UNSET
    former_slugs: list[str] | Unset = UNSET
    modules: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        role: None | str
        if isinstance(self.role, str):
            role = self.role
        else:
            role = self.role

        access = self.access.to_dict()

        apps = []
        for apps_item_data in self.apps:
            apps_item = apps_item_data.to_dict()
            apps.append(apps_item)

        name = self.name

        slug = self.slug

        former_slugs: list[str] | Unset = UNSET
        if not isinstance(self.former_slugs, Unset):
            former_slugs = self.former_slugs

        modules: list[str] | Unset = UNSET
        if not isinstance(self.modules, Unset):
            modules = self.modules

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "role": role,
                "access": access,
                "apps": apps,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if slug is not UNSET:
            field_dict["slug"] = slug
        if former_slugs is not UNSET:
            field_dict["former_slugs"] = former_slugs
        if modules is not UNSET:
            field_dict["modules"] = modules

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_entitlement import AppEntitlement  # noqa: PLC0415
        from ..models.entitlement_access import EntitlementAccess  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_role(data: object) -> None | OrganizationEntitlementRoleEnum:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                role_type_0 = check_organization_entitlement_role_enum(data)

                return role_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrganizationEntitlementRoleEnum, data)

        role = _parse_role(d.pop("role"))

        access = EntitlementAccess.from_dict(d.pop("access"))

        apps = []
        _apps = d.pop("apps")
        for apps_item_data in _apps:
            apps_item = AppEntitlement.from_dict(apps_item_data)

            apps.append(apps_item)

        name = d.pop("name", UNSET)

        slug = d.pop("slug", UNSET)

        former_slugs = cast(list[str], d.pop("former_slugs", UNSET))

        modules = cast(list[str], d.pop("modules", UNSET))

        organization_entitlement = cls(
            id=id,
            role=role,
            access=access,
            apps=apps,
            name=name,
            slug=slug,
            former_slugs=former_slugs,
            modules=modules,
        )

        organization_entitlement.additional_properties = d
        return organization_entitlement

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
