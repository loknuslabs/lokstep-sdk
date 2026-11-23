from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.checksum_policy_enum import check_checksum_policy_enum
from ..models.checksum_policy_enum import ChecksumPolicyEnum
from ..models.expiration_policy_enum import check_expiration_policy_enum
from ..models.expiration_policy_enum import ExpirationPolicyEnum
from ..types import UNSET, Unset
from typing import cast


T = TypeVar("T", bound="PatchedLicenseRulesRequest")


@_attrs_define
class PatchedLicenseRulesRequest:
    """
    Attributes:
        max_activations (int | Unset):
        expiration_policy (ExpirationPolicyEnum | Unset): * `never` - Never expires
            * `fixed_days` - Expires after a fixed number of days from creation
            * `per_license` - Expiration set individually on each license
        default_expiration_days (int | None | Unset): Used when expiration_policy is fixed_days.
        checksum_policy (ChecksumPolicyEnum | Unset): * `strict` - Strict (enforce build checksum)
            * `allow_any` - Allow any build (skip checksum validation)
        allow_free_trial (bool | Unset): Let signed-in users start one self-service free trial license for this
            application.
        trial_days (int | Unset):
        is_active (bool | Unset):
    """

    max_activations: int | Unset = UNSET
    expiration_policy: ExpirationPolicyEnum | Unset = UNSET
    default_expiration_days: int | None | Unset = UNSET
    checksum_policy: ChecksumPolicyEnum | Unset = UNSET
    allow_free_trial: bool | Unset = UNSET
    trial_days: int | Unset = UNSET
    is_active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_activations = self.max_activations

        expiration_policy: str | Unset = UNSET
        if not isinstance(self.expiration_policy, Unset):
            expiration_policy = self.expiration_policy

        default_expiration_days: int | None | Unset
        if isinstance(self.default_expiration_days, Unset):
            default_expiration_days = UNSET
        else:
            default_expiration_days = self.default_expiration_days

        checksum_policy: str | Unset = UNSET
        if not isinstance(self.checksum_policy, Unset):
            checksum_policy = self.checksum_policy

        allow_free_trial = self.allow_free_trial

        trial_days = self.trial_days

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_activations is not UNSET:
            field_dict["max_activations"] = max_activations
        if expiration_policy is not UNSET:
            field_dict["expiration_policy"] = expiration_policy
        if default_expiration_days is not UNSET:
            field_dict["default_expiration_days"] = default_expiration_days
        if checksum_policy is not UNSET:
            field_dict["checksum_policy"] = checksum_policy
        if allow_free_trial is not UNSET:
            field_dict["allow_free_trial"] = allow_free_trial
        if trial_days is not UNSET:
            field_dict["trial_days"] = trial_days
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.max_activations, Unset):
            files.append(
                ("max_activations", (None, str(self.max_activations).encode(), "text/plain"))
            )

        if not isinstance(self.expiration_policy, Unset):
            files.append(
                ("expiration_policy", (None, str(self.expiration_policy).encode(), "text/plain"))
            )

        if not isinstance(self.default_expiration_days, Unset):
            if isinstance(self.default_expiration_days, int):
                files.append(
                    (
                        "default_expiration_days",
                        (None, str(self.default_expiration_days).encode(), "text/plain"),
                    )
                )
            else:
                files.append(
                    (
                        "default_expiration_days",
                        (None, str(self.default_expiration_days).encode(), "text/plain"),
                    )
                )

        if not isinstance(self.checksum_policy, Unset):
            files.append(
                ("checksum_policy", (None, str(self.checksum_policy).encode(), "text/plain"))
            )

        if not isinstance(self.allow_free_trial, Unset):
            files.append(
                ("allow_free_trial", (None, str(self.allow_free_trial).encode(), "text/plain"))
            )

        if not isinstance(self.trial_days, Unset):
            files.append(("trial_days", (None, str(self.trial_days).encode(), "text/plain")))

        if not isinstance(self.is_active, Unset):
            files.append(("is_active", (None, str(self.is_active).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_activations = d.pop("max_activations", UNSET)

        _expiration_policy = d.pop("expiration_policy", UNSET)
        expiration_policy: ExpirationPolicyEnum | Unset
        if isinstance(_expiration_policy, Unset):
            expiration_policy = UNSET
        else:
            expiration_policy = check_expiration_policy_enum(_expiration_policy)

        def _parse_default_expiration_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_expiration_days = _parse_default_expiration_days(
            d.pop("default_expiration_days", UNSET)
        )

        _checksum_policy = d.pop("checksum_policy", UNSET)
        checksum_policy: ChecksumPolicyEnum | Unset
        if isinstance(_checksum_policy, Unset):
            checksum_policy = UNSET
        else:
            checksum_policy = check_checksum_policy_enum(_checksum_policy)

        allow_free_trial = d.pop("allow_free_trial", UNSET)

        trial_days = d.pop("trial_days", UNSET)

        is_active = d.pop("is_active", UNSET)

        patched_license_rules_request = cls(
            max_activations=max_activations,
            expiration_policy=expiration_policy,
            default_expiration_days=default_expiration_days,
            checksum_policy=checksum_policy,
            allow_free_trial=allow_free_trial,
            trial_days=trial_days,
            is_active=is_active,
        )

        patched_license_rules_request.additional_properties = d
        return patched_license_rules_request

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
