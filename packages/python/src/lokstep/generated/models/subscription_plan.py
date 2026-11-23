from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.subscription_plan_scope_enum import (
    SubscriptionPlanScopeEnum,
    check_subscription_plan_scope_enum,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SubscriptionPlan")


@_attrs_define
class SubscriptionPlan:
    """
    Attributes:
        id (UUID):
        name (str):
        slug (str):
        monthly_price (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        scope (SubscriptionPlanScopeEnum | Unset): * `organization` - Organization
            * `application` - Application Default: 'organization'.
        organization (None | Unset | UUID): Optional owner for custom org-specific plans.
        app (None | Unset | UUID): Required when scope is application.
        yearly_price (None | str | Unset):
        description (str | Unset):
        is_active (bool | Unset):
    """

    id: UUID
    name: str
    slug: str
    monthly_price: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    scope: SubscriptionPlanScopeEnum | Unset = "organization"
    organization: None | Unset | UUID = UNSET
    app: None | Unset | UUID = UNSET
    yearly_price: None | str | Unset = UNSET
    description: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        slug = self.slug

        monthly_price = self.monthly_price

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope

        organization: None | str | Unset
        if isinstance(self.organization, Unset):
            organization = UNSET
        elif isinstance(self.organization, UUID):
            organization = str(self.organization)
        else:
            organization = self.organization

        app: None | str | Unset
        if isinstance(self.app, Unset):
            app = UNSET
        elif isinstance(self.app, UUID):
            app = str(self.app)
        else:
            app = self.app

        yearly_price: None | str | Unset
        if isinstance(self.yearly_price, Unset):
            yearly_price = UNSET
        else:
            yearly_price = self.yearly_price

        description = self.description

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "monthly_price": monthly_price,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if scope is not UNSET:
            field_dict["scope"] = scope
        if organization is not UNSET:
            field_dict["organization"] = organization
        if app is not UNSET:
            field_dict["app"] = app
        if yearly_price is not UNSET:
            field_dict["yearly_price"] = yearly_price
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        slug = d.pop("slug")

        monthly_price = d.pop("monthly_price")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _scope = d.pop("scope", UNSET)
        scope: SubscriptionPlanScopeEnum | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = check_subscription_plan_scope_enum(_scope)

        def _parse_organization(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                organization_type_0 = UUID(data)

                return organization_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        organization = _parse_organization(d.pop("organization", UNSET))

        def _parse_app(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                app_type_0 = UUID(data)

                return app_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        app = _parse_app(d.pop("app", UNSET))

        def _parse_yearly_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        yearly_price = _parse_yearly_price(d.pop("yearly_price", UNSET))

        description = d.pop("description", UNSET)

        is_active = d.pop("is_active", UNSET)

        subscription_plan = cls(
            id=id,
            name=name,
            slug=slug,
            monthly_price=monthly_price,
            created_at=created_at,
            updated_at=updated_at,
            scope=scope,
            organization=organization,
            app=app,
            yearly_price=yearly_price,
            description=description,
            is_active=is_active,
        )

        subscription_plan.additional_properties = d
        return subscription_plan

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
