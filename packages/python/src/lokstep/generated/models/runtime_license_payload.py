from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.error_enum import ErrorEnum, check_error_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="RuntimeLicensePayload")


@_attrs_define
class RuntimeLicensePayload:
    """Documentation only: the signed payload. Failures carry ``error`` instead of the last two fields.

    Attributes:
        valid (bool):
        app_id (UUID):
        build_id (None | UUID):
        installation_id (str):
        nonce (str):
        issued_at (str): UTC, YYYY-MM-DDTHH:MM:SSZ
        error (ErrorEnum | Unset): * `LICENSE_INVALID` - LICENSE_INVALID
            * `LICENSE_REVOKED` - LICENSE_REVOKED
            * `BUILD_IDENTITY_INVALID` - BUILD_IDENTITY_INVALID
            * `BUILD_REVOKED` - BUILD_REVOKED
            * `ACTIVATION_LIMIT_REACHED` - ACTIVATION_LIMIT_REACHED
            * `DEV_MODE_LICENSE_REQUIRED` - DEV_MODE_LICENSE_REQUIRED
        revalidate_after (str | Unset): issued_at + 24h; success only
        license_expires_at (None | str | Unset): Success only
    """

    valid: bool
    app_id: UUID
    build_id: None | UUID
    installation_id: str
    nonce: str
    issued_at: str
    error: ErrorEnum | Unset = UNSET
    revalidate_after: str | Unset = UNSET
    license_expires_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        valid = self.valid

        app_id = str(self.app_id)

        build_id: None | str
        if isinstance(self.build_id, UUID):
            build_id = str(self.build_id)
        else:
            build_id = self.build_id

        installation_id = self.installation_id

        nonce = self.nonce

        issued_at = self.issued_at

        error: str | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error

        revalidate_after = self.revalidate_after

        license_expires_at: None | str | Unset
        if isinstance(self.license_expires_at, Unset):
            license_expires_at = UNSET
        else:
            license_expires_at = self.license_expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "valid": valid,
                "app_id": app_id,
                "build_id": build_id,
                "installation_id": installation_id,
                "nonce": nonce,
                "issued_at": issued_at,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if revalidate_after is not UNSET:
            field_dict["revalidate_after"] = revalidate_after
        if license_expires_at is not UNSET:
            field_dict["license_expires_at"] = license_expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        valid = d.pop("valid")

        app_id = UUID(d.pop("app_id"))

        def _parse_build_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                build_id_type_0 = UUID(data)

                return build_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        build_id = _parse_build_id(d.pop("build_id"))

        installation_id = d.pop("installation_id")

        nonce = d.pop("nonce")

        issued_at = d.pop("issued_at")

        _error = d.pop("error", UNSET)
        error: ErrorEnum | Unset
        if isinstance(_error, Unset):
            error = UNSET
        else:
            error = check_error_enum(_error)

        revalidate_after = d.pop("revalidate_after", UNSET)

        def _parse_license_expires_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        license_expires_at = _parse_license_expires_at(d.pop("license_expires_at", UNSET))

        runtime_license_payload = cls(
            valid=valid,
            app_id=app_id,
            build_id=build_id,
            installation_id=installation_id,
            nonce=nonce,
            issued_at=issued_at,
            error=error,
            revalidate_after=revalidate_after,
            license_expires_at=license_expires_at,
        )

        runtime_license_payload.additional_properties = d
        return runtime_license_payload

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
