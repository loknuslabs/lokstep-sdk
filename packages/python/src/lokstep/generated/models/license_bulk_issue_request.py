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
from ..models.license_type_enum import check_license_type_enum
from ..models.license_type_enum import LicenseTypeEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="LicenseBulkIssueRequest")


@_attrs_define
class LicenseBulkIssueRequest:
    """Issue several complimentary licenses in one request, either to listed emails or as unassigned keys.

    Attributes:
        app (UUID | Unset):
        license_type (LicenseTypeEnum | Unset): * `paid` - Paid
            * `trial` - Free trial
            * `complimentary` - Complimentary
            * `beta` - Beta tester
            * `development` - Development Default: 'beta'.
        recipients (list[str] | Unset):
        count (int | Unset):
        expires_at (datetime.datetime | None | Unset):
        max_activations (int | None | Unset):
        checksum_policy (ChecksumPolicyEnum | None | Unset):
        note (str | Unset):
        send_email (bool | Unset):  Default: True.
    """

    app: UUID | Unset = UNSET
    license_type: LicenseTypeEnum | Unset = "beta"
    recipients: list[str] | Unset = UNSET
    count: int | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    max_activations: int | None | Unset = UNSET
    checksum_policy: ChecksumPolicyEnum | None | Unset = UNSET
    note: str | Unset = UNSET
    send_email: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        license_type: str | Unset = UNSET
        if not isinstance(self.license_type, Unset):
            license_type = self.license_type

        recipients: list[str] | Unset = UNSET
        if not isinstance(self.recipients, Unset):
            recipients = self.recipients

        count = self.count

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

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
        else:
            checksum_policy = self.checksum_policy

        note = self.note

        send_email = self.send_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if license_type is not UNSET:
            field_dict["license_type"] = license_type
        if recipients is not UNSET:
            field_dict["recipients"] = recipients
        if count is not UNSET:
            field_dict["count"] = count
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if max_activations is not UNSET:
            field_dict["max_activations"] = max_activations
        if checksum_policy is not UNSET:
            field_dict["checksum_policy"] = checksum_policy
        if note is not UNSET:
            field_dict["note"] = note
        if send_email is not UNSET:
            field_dict["send_email"] = send_email

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.license_type, Unset):
            files.append(("license_type", (None, str(self.license_type).encode(), "text/plain")))

        if not isinstance(self.recipients, Unset):
            for recipients_item_element in self.recipients:
                files.append(
                    ("recipients", (None, str(recipients_item_element).encode(), "text/plain"))
                )

        if not isinstance(self.count, Unset):
            files.append(("count", (None, str(self.count).encode(), "text/plain")))

        if not isinstance(self.expires_at, Unset):
            if isinstance(self.expires_at, datetime.datetime):
                files.append(
                    ("expires_at", (None, self.expires_at.isoformat().encode(), "text/plain"))
                )
            else:
                files.append(("expires_at", (None, str(self.expires_at).encode(), "text/plain")))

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
            else:
                files.append(
                    ("checksum_policy", (None, str(self.checksum_policy).encode(), "text/plain"))
                )

        if not isinstance(self.note, Unset):
            files.append(("note", (None, str(self.note).encode(), "text/plain")))

        if not isinstance(self.send_email, Unset):
            files.append(("send_email", (None, str(self.send_email).encode(), "text/plain")))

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

        _license_type = d.pop("license_type", UNSET)
        license_type: LicenseTypeEnum | Unset
        if isinstance(_license_type, Unset):
            license_type = UNSET
        else:
            license_type = check_license_type_enum(_license_type)

        recipients = cast(list[str], d.pop("recipients", UNSET))

        count = d.pop("count", UNSET)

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

        def _parse_max_activations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_activations = _parse_max_activations(d.pop("max_activations", UNSET))

        def _parse_checksum_policy(data: object) -> ChecksumPolicyEnum | None | Unset:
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
            return cast(ChecksumPolicyEnum | None | Unset, data)

        checksum_policy = _parse_checksum_policy(d.pop("checksum_policy", UNSET))

        note = d.pop("note", UNSET)

        send_email = d.pop("send_email", UNSET)

        license_bulk_issue_request = cls(
            app=app,
            license_type=license_type,
            recipients=recipients,
            count=count,
            expires_at=expires_at,
            max_activations=max_activations,
            checksum_policy=checksum_policy,
            note=note,
            send_email=send_email,
        )

        license_bulk_issue_request.additional_properties = d
        return license_bulk_issue_request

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
