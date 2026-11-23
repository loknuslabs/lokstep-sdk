from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.blank_enum import BlankEnum
from ..models.blank_enum import check_blank_enum
from ..models.checksum_policy_enum import check_checksum_policy_enum
from ..models.checksum_policy_enum import ChecksumPolicyEnum
from ..models.license_type_enum import check_license_type_enum
from ..models.license_type_enum import LicenseTypeEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="PatchedLicenseKeyRequest")


@_attrs_define
class PatchedLicenseKeyRequest:
    """
    Attributes:
        app (UUID | Unset):
        user (int | None | Unset):
        recipient_email (str | Unset):
        license_type (LicenseTypeEnum | Unset): * `paid` - Paid
            * `trial` - Free trial
            * `complimentary` - Complimentary
            * `beta` - Beta tester
            * `development` - Development
        note (str | Unset):
        max_activations (int | None | Unset):
        checksum_policy (BlankEnum | ChecksumPolicyEnum | None | Unset):
        is_active (bool | Unset):
        expires_at (datetime.datetime | None | Unset):
        last_validated (datetime.datetime | None | Unset):
    """

    app: UUID | Unset = UNSET
    user: int | None | Unset = UNSET
    recipient_email: str | Unset = UNSET
    license_type: LicenseTypeEnum | Unset = UNSET
    note: str | Unset = UNSET
    max_activations: int | None | Unset = UNSET
    checksum_policy: BlankEnum | ChecksumPolicyEnum | None | Unset = UNSET
    is_active: bool | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    last_validated: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        user: int | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        recipient_email = self.recipient_email

        license_type: str | Unset = UNSET
        if not isinstance(self.license_type, Unset):
            license_type = self.license_type

        note = self.note

        max_activations: int | None | Unset
        if isinstance(self.max_activations, Unset):
            max_activations = UNSET
        else:
            max_activations = self.max_activations

        checksum_policy: None | str | Unset
        if isinstance(self.checksum_policy, Unset):
            checksum_policy = UNSET
        elif isinstance(self.checksum_policy, str):
            checksum_policy = self.checksum_policy
        elif isinstance(self.checksum_policy, str):
            checksum_policy = self.checksum_policy
        else:
            checksum_policy = self.checksum_policy

        is_active = self.is_active

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        last_validated: None | str | Unset
        if isinstance(self.last_validated, Unset):
            last_validated = UNSET
        elif isinstance(self.last_validated, datetime.datetime):
            last_validated = self.last_validated.isoformat()
        else:
            last_validated = self.last_validated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if user is not UNSET:
            field_dict["user"] = user
        if recipient_email is not UNSET:
            field_dict["recipient_email"] = recipient_email
        if license_type is not UNSET:
            field_dict["license_type"] = license_type
        if note is not UNSET:
            field_dict["note"] = note
        if max_activations is not UNSET:
            field_dict["max_activations"] = max_activations
        if checksum_policy is not UNSET:
            field_dict["checksum_policy"] = checksum_policy
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if last_validated is not UNSET:
            field_dict["last_validated"] = last_validated

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.user, Unset):
            if isinstance(self.user, int):
                files.append(("user", (None, str(self.user).encode(), "text/plain")))
            else:
                files.append(("user", (None, str(self.user).encode(), "text/plain")))

        if not isinstance(self.recipient_email, Unset):
            files.append(
                ("recipient_email", (None, str(self.recipient_email).encode(), "text/plain"))
            )

        if not isinstance(self.license_type, Unset):
            files.append(("license_type", (None, str(self.license_type).encode(), "text/plain")))

        if not isinstance(self.note, Unset):
            files.append(("note", (None, str(self.note).encode(), "text/plain")))

        if not isinstance(self.max_activations, Unset):
            if isinstance(self.max_activations, int):
                files.append(
                    ("max_activations", (None, str(self.max_activations).encode(), "text/plain"))
                )
            else:
                files.append(
                    ("max_activations", (None, str(self.max_activations).encode(), "text/plain"))
                )

        if not isinstance(self.checksum_policy, Unset):
            if isinstance(self.checksum_policy, str):
                files.append(
                    ("checksum_policy", (None, str(self.checksum_policy).encode(), "text/plain"))
                )
            elif isinstance(self.checksum_policy, str):
                files.append(
                    ("checksum_policy", (None, str(self.checksum_policy).encode(), "text/plain"))
                )
            else:
                files.append(
                    ("checksum_policy", (None, str(self.checksum_policy).encode(), "text/plain"))
                )

        if not isinstance(self.is_active, Unset):
            files.append(("is_active", (None, str(self.is_active).encode(), "text/plain")))

        if not isinstance(self.expires_at, Unset):
            if isinstance(self.expires_at, datetime.datetime):
                files.append(
                    ("expires_at", (None, self.expires_at.isoformat().encode(), "text/plain"))
                )
            else:
                files.append(("expires_at", (None, str(self.expires_at).encode(), "text/plain")))

        if not isinstance(self.last_validated, Unset):
            if isinstance(self.last_validated, datetime.datetime):
                files.append(
                    (
                        "last_validated",
                        (None, self.last_validated.isoformat().encode(), "text/plain"),
                    )
                )
            else:
                files.append(
                    ("last_validated", (None, str(self.last_validated).encode(), "text/plain"))
                )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _app = d.pop("app", UNSET)
        app: UUID | Unset
        if isinstance(_app, Unset):
            app = UNSET
        else:
            app = UUID(_app)

        def _parse_user(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        recipient_email = d.pop("recipient_email", UNSET)

        _license_type = d.pop("license_type", UNSET)
        license_type: LicenseTypeEnum | Unset
        if isinstance(_license_type, Unset):
            license_type = UNSET
        else:
            license_type = check_license_type_enum(_license_type)

        note = d.pop("note", UNSET)

        def _parse_max_activations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_activations = _parse_max_activations(d.pop("max_activations", UNSET))

        def _parse_checksum_policy(data: object) -> BlankEnum | ChecksumPolicyEnum | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checksum_policy_type_0 = check_checksum_policy_enum(data)

                return checksum_policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checksum_policy_type_1 = check_blank_enum(data)

                return checksum_policy_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BlankEnum | ChecksumPolicyEnum | None | Unset, data)

        checksum_policy = _parse_checksum_policy(d.pop("checksum_policy", UNSET))

        is_active = d.pop("is_active", UNSET)

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        def _parse_last_validated(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_validated_type_0 = datetime.datetime.fromisoformat(data)

                return last_validated_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_validated = _parse_last_validated(d.pop("last_validated", UNSET))

        patched_license_key_request = cls(
            app=app,
            user=user,
            recipient_email=recipient_email,
            license_type=license_type,
            note=note,
            max_activations=max_activations,
            checksum_policy=checksum_policy,
            is_active=is_active,
            expires_at=expires_at,
            last_validated=last_validated,
        )

        patched_license_key_request.additional_properties = d
        return patched_license_key_request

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
