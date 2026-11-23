from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.auth_type_enum import AuthTypeEnum
from ..models.auth_type_enum import check_auth_type_enum
from ..models.git_hub_credential_summary_status_enum import (
    check_git_hub_credential_summary_status_enum,
)
from ..models.git_hub_credential_summary_status_enum import GitHubCredentialSummaryStatusEnum
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="GitHubCredentialSummary")


@_attrs_define
class GitHubCredentialSummary:
    """What an administrator may see about a credential. The secret itself is never serialized.

    Attributes:
        id (UUID):
        auth_type (AuthTypeEnum): * `token` - Fine-grained token
            * `app_installation` - GitHub App installation
        token_last4 (str):
        github_login (str):
        installation_id (int | None):
        status (GitHubCredentialSummaryStatusEnum): * `active` - Active
            * `invalid` - Invalid
            * `revoked` - Revoked
        last_validated_at (datetime.datetime | None):
    """

    id: UUID
    auth_type: AuthTypeEnum
    token_last4: str
    github_login: str
    installation_id: int | None
    status: GitHubCredentialSummaryStatusEnum
    last_validated_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        auth_type: str = self.auth_type

        token_last4 = self.token_last4

        github_login = self.github_login

        installation_id: int | None
        installation_id = self.installation_id

        status: str = self.status

        last_validated_at: None | str
        if isinstance(self.last_validated_at, datetime.datetime):
            last_validated_at = self.last_validated_at.isoformat()
        else:
            last_validated_at = self.last_validated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "auth_type": auth_type,
                "token_last4": token_last4,
                "github_login": github_login,
                "installation_id": installation_id,
                "status": status,
                "last_validated_at": last_validated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        auth_type = check_auth_type_enum(d.pop("auth_type"))

        token_last4 = d.pop("token_last4")

        github_login = d.pop("github_login")

        def _parse_installation_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        installation_id = _parse_installation_id(d.pop("installation_id"))

        status = check_git_hub_credential_summary_status_enum(d.pop("status"))

        def _parse_last_validated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_validated_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_validated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_validated_at = _parse_last_validated_at(d.pop("last_validated_at"))

        git_hub_credential_summary = cls(
            id=id,
            auth_type=auth_type,
            token_last4=token_last4,
            github_login=github_login,
            installation_id=installation_id,
            status=status,
            last_validated_at=last_validated_at,
        )

        git_hub_credential_summary.additional_properties = d
        return git_hub_credential_summary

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
