from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.scope_enum import check_scope_enum
from ..models.scope_enum import ScopeEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID


T = TypeVar("T", bound="PatchedSubscriptionPlanRequest")


@_attrs_define
class PatchedSubscriptionPlanRequest:
    """
    Attributes:
        scope (ScopeEnum | Unset): * `organization` - Organization
            * `application` - Application Default: 'organization'.
        organization (None | Unset | UUID): Optional owner for custom org-specific plans.
        app (None | Unset | UUID): Required when scope is application.
        name (str | Unset):
        monthly_price (str | Unset):
        yearly_price (None | str | Unset):
        description (str | Unset):
        is_active (bool | Unset):
    """

    scope: ScopeEnum | Unset = "organization"
    organization: None | Unset | UUID = UNSET
    app: None | Unset | UUID = UNSET
    name: str | Unset = UNSET
    monthly_price: str | Unset = UNSET
    yearly_price: None | str | Unset = UNSET
    description: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        name = self.name

        monthly_price = self.monthly_price

        yearly_price: None | str | Unset
        if isinstance(self.yearly_price, Unset):
            yearly_price = UNSET
        else:
            yearly_price = self.yearly_price

        description = self.description

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if scope is not UNSET:
            field_dict["scope"] = scope
        if organization is not UNSET:
            field_dict["organization"] = organization
        if app is not UNSET:
            field_dict["app"] = app
        if name is not UNSET:
            field_dict["name"] = name
        if monthly_price is not UNSET:
            field_dict["monthly_price"] = monthly_price
        if yearly_price is not UNSET:
            field_dict["yearly_price"] = yearly_price
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.scope, Unset):
            files.append(("scope", (None, str(self.scope).encode(), "text/plain")))

        if not isinstance(self.organization, Unset):
            if isinstance(self.organization, UUID):
                files.append(("organization", (None, str(self.organization), "text/plain")))
            else:
                files.append(
                    ("organization", (None, str(self.organization).encode(), "text/plain"))
                )

        if not isinstance(self.app, Unset):
            if isinstance(self.app, UUID):
                files.append(("app", (None, str(self.app), "text/plain")))
            else:
                files.append(("app", (None, str(self.app).encode(), "text/plain")))

        if not isinstance(self.name, Unset):
            files.append(("name", (None, str(self.name).encode(), "text/plain")))

        if not isinstance(self.monthly_price, Unset):
            files.append(("monthly_price", (None, str(self.monthly_price).encode(), "text/plain")))

        if not isinstance(self.yearly_price, Unset):
            if isinstance(self.yearly_price, str):
                files.append(
                    ("yearly_price", (None, str(self.yearly_price).encode(), "text/plain"))
                )
            else:
                files.append(
                    ("yearly_price", (None, str(self.yearly_price).encode(), "text/plain"))
                )

        if not isinstance(self.description, Unset):
            files.append(("description", (None, str(self.description).encode(), "text/plain")))

        if not isinstance(self.is_active, Unset):
            files.append(("is_active", (None, str(self.is_active).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _scope = d.pop("scope", UNSET)
        scope: ScopeEnum | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = check_scope_enum(_scope)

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

        name = d.pop("name", UNSET)

        monthly_price = d.pop("monthly_price", UNSET)

        def _parse_yearly_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        yearly_price = _parse_yearly_price(d.pop("yearly_price", UNSET))

        description = d.pop("description", UNSET)

        is_active = d.pop("is_active", UNSET)

        patched_subscription_plan_request = cls(
            scope=scope,
            organization=organization,
            app=app,
            name=name,
            monthly_price=monthly_price,
            yearly_price=yearly_price,
            description=description,
            is_active=is_active,
        )

        patched_subscription_plan_request.additional_properties = d
        return patched_subscription_plan_request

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
