from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID

if TYPE_CHECKING:
    from ..models.git_hub_credential_summary import GitHubCredentialSummary


T = TypeVar("T", bound="GitHubAppInstallationResponse")


@_attrs_define
class GitHubAppInstallationResponse:
    """
    Attributes:
        app (UUID):
        organization (UUID):
        credential (GitHubCredentialSummary): What an administrator may see about a credential. The secret itself is
            never serialized.
        repositories (list[str]):
    """

    app: UUID
    organization: UUID
    credential: GitHubCredentialSummary
    repositories: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.git_hub_credential_summary import GitHubCredentialSummary  # noqa: PLC0415

        app = str(self.app)

        organization = str(self.organization)

        credential = self.credential.to_dict()

        repositories = self.repositories

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app": app,
                "organization": organization,
                "credential": credential,
                "repositories": repositories,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.git_hub_credential_summary import GitHubCredentialSummary  # noqa: PLC0415

        d = dict(src_dict)
        app = UUID(d.pop("app"))

        organization = UUID(d.pop("organization"))

        credential = GitHubCredentialSummary.from_dict(d.pop("credential"))

        repositories = cast(list[str], d.pop("repositories"))

        git_hub_app_installation_response = cls(
            app=app,
            organization=organization,
            credential=credential,
            repositories=repositories,
        )

        git_hub_app_installation_response.additional_properties = d
        return git_hub_app_installation_response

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
