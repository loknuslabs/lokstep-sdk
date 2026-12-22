from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicySettingsRequest")


@_attrs_define
class PolicySettingsRequest:
    """Writable settings; every field is optional and null means "inherit".

    Attributes:
        licensing_required (bool | None | Unset):
        integrity_required (bool | None | Unset):
        update_check_enabled (bool | None | Unset):
        update_check_on_startup (bool | None | Unset):
        license_grace_hours (int | None | Unset):
        require_oidc (bool | None | Unset):
        require_promotion (bool | None | Unset):
        max_activations (int | None | Unset):
    """

    licensing_required: bool | None | Unset = UNSET
    integrity_required: bool | None | Unset = UNSET
    update_check_enabled: bool | None | Unset = UNSET
    update_check_on_startup: bool | None | Unset = UNSET
    license_grace_hours: int | None | Unset = UNSET
    require_oidc: bool | None | Unset = UNSET
    require_promotion: bool | None | Unset = UNSET
    max_activations: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        licensing_required: bool | None | Unset
        if isinstance(self.licensing_required, Unset):
            licensing_required = UNSET
        else:
            licensing_required = self.licensing_required

        integrity_required: bool | None | Unset
        if isinstance(self.integrity_required, Unset):
            integrity_required = UNSET
        else:
            integrity_required = self.integrity_required

        update_check_enabled: bool | None | Unset
        if isinstance(self.update_check_enabled, Unset):
            update_check_enabled = UNSET
        else:
            update_check_enabled = self.update_check_enabled

        update_check_on_startup: bool | None | Unset
        if isinstance(self.update_check_on_startup, Unset):
            update_check_on_startup = UNSET
        else:
            update_check_on_startup = self.update_check_on_startup

        license_grace_hours: int | None | Unset
        if isinstance(self.license_grace_hours, Unset):
            license_grace_hours = UNSET
        else:
            license_grace_hours = self.license_grace_hours

        require_oidc: bool | None | Unset
        if isinstance(self.require_oidc, Unset):
            require_oidc = UNSET
        else:
            require_oidc = self.require_oidc

        require_promotion: bool | None | Unset
        if isinstance(self.require_promotion, Unset):
            require_promotion = UNSET
        else:
            require_promotion = self.require_promotion

        max_activations: int | None | Unset
        if isinstance(self.max_activations, Unset):
            max_activations = UNSET
        else:
            max_activations = self.max_activations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if licensing_required is not UNSET:
            field_dict["licensing_required"] = licensing_required
        if integrity_required is not UNSET:
            field_dict["integrity_required"] = integrity_required
        if update_check_enabled is not UNSET:
            field_dict["update_check_enabled"] = update_check_enabled
        if update_check_on_startup is not UNSET:
            field_dict["update_check_on_startup"] = update_check_on_startup
        if license_grace_hours is not UNSET:
            field_dict["license_grace_hours"] = license_grace_hours
        if require_oidc is not UNSET:
            field_dict["require_oidc"] = require_oidc
        if require_promotion is not UNSET:
            field_dict["require_promotion"] = require_promotion
        if max_activations is not UNSET:
            field_dict["max_activations"] = max_activations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_licensing_required(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        licensing_required = _parse_licensing_required(d.pop("licensing_required", UNSET))

        def _parse_integrity_required(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        integrity_required = _parse_integrity_required(d.pop("integrity_required", UNSET))

        def _parse_update_check_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        update_check_enabled = _parse_update_check_enabled(d.pop("update_check_enabled", UNSET))

        def _parse_update_check_on_startup(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        update_check_on_startup = _parse_update_check_on_startup(
            d.pop("update_check_on_startup", UNSET)
        )

        def _parse_license_grace_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        license_grace_hours = _parse_license_grace_hours(d.pop("license_grace_hours", UNSET))

        def _parse_require_oidc(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        require_oidc = _parse_require_oidc(d.pop("require_oidc", UNSET))

        def _parse_require_promotion(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        require_promotion = _parse_require_promotion(d.pop("require_promotion", UNSET))

        def _parse_max_activations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_activations = _parse_max_activations(d.pop("max_activations", UNSET))

        policy_settings_request = cls(
            licensing_required=licensing_required,
            integrity_required=integrity_required,
            update_check_enabled=update_check_enabled,
            update_check_on_startup=update_check_on_startup,
            license_grace_hours=license_grace_hours,
            require_oidc=require_oidc,
            require_promotion=require_promotion,
            max_activations=max_activations,
        )

        policy_settings_request.additional_properties = d
        return policy_settings_request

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
