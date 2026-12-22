from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_signing_key_status_enum import (
    AppSigningKeyStatusEnum,
    check_app_signing_key_status_enum,
)

T = TypeVar("T", bound="AppSigningKey")


@_attrs_define
class AppSigningKey:
    """Public view of a signing key. The private key is never serialized.

    Attributes:
        id (UUID):
        kid (str):
        status (AppSigningKeyStatusEnum): * `active` - active
            * `retired` - retired
            * `revoked` - revoked
        public_key (str):
        certificate (Any):
        certificate_signature (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        retired_at (datetime.datetime | None):
        revoked_at (datetime.datetime | None):
        revoked_reason (str):
    """

    id: UUID
    kid: str
    status: AppSigningKeyStatusEnum
    public_key: str
    certificate: Any
    certificate_signature: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    retired_at: datetime.datetime | None
    revoked_at: datetime.datetime | None
    revoked_reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kid = self.kid

        status: str = self.status

        public_key = self.public_key

        certificate = self.certificate

        certificate_signature = self.certificate_signature

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        retired_at: None | str
        if isinstance(self.retired_at, datetime.datetime):
            retired_at = self.retired_at.isoformat()
        else:
            retired_at = self.retired_at

        revoked_at: None | str
        if isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        revoked_reason = self.revoked_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kid": kid,
                "status": status,
                "public_key": public_key,
                "certificate": certificate,
                "certificate_signature": certificate_signature,
                "created_at": created_at,
                "updated_at": updated_at,
                "retired_at": retired_at,
                "revoked_at": revoked_at,
                "revoked_reason": revoked_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kid = d.pop("kid")

        status = check_app_signing_key_status_enum(d.pop("status"))

        public_key = d.pop("public_key")

        certificate = d.pop("certificate")

        certificate_signature = d.pop("certificate_signature")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_retired_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                retired_at_type_0 = datetime.datetime.fromisoformat(data)

                return retired_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        retired_at = _parse_retired_at(d.pop("retired_at"))

        def _parse_revoked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at"))

        revoked_reason = d.pop("revoked_reason")

        app_signing_key = cls(
            id=id,
            kid=kid,
            status=status,
            public_key=public_key,
            certificate=certificate,
            certificate_signature=certificate_signature,
            created_at=created_at,
            updated_at=updated_at,
            retired_at=retired_at,
            revoked_at=revoked_at,
            revoked_reason=revoked_reason,
        )

        app_signing_key.additional_properties = d
        return app_signing_key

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
