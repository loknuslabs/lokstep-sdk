from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.git_hub_credential_summary import GitHubCredentialSummary


T = TypeVar("T", bound="GitHubRepository")


@_attrs_define
class GitHubRepository:
    """
    Attributes:
        id (UUID):
        app (UUID):
        full_name (str):
        owner (str):
        name (str):
        html_url (str):
        is_private (bool):
        show_in_catalog (bool):
        is_primary (bool):
        catalog_link_id (None | UUID):
        description (str):
        default_branch (str):
        language (str):
        license_ (str):
        topics (Any):
        stars (int):
        forks (int):
        open_issues (int):
        latest_release (str):
        latest_release_url (str):
        pushed_at (datetime.datetime | None):
        has_issues (bool):
        can_create_issues (bool):
        last_synced_at (datetime.datetime | None):
        last_sync_error (str):
        webhook_active (bool):
        credential (GitHubCredentialSummary): What an administrator may see about a credential. The secret itself is
            never serialized.
        created_at (datetime.datetime):
    """

    id: UUID
    app: UUID
    full_name: str
    owner: str
    name: str
    html_url: str
    is_private: bool
    show_in_catalog: bool
    is_primary: bool
    catalog_link_id: None | UUID
    description: str
    default_branch: str
    language: str
    license_: str
    topics: Any
    stars: int
    forks: int
    open_issues: int
    latest_release: str
    latest_release_url: str
    pushed_at: datetime.datetime | None
    has_issues: bool
    can_create_issues: bool
    last_synced_at: datetime.datetime | None
    last_sync_error: str
    webhook_active: bool
    credential: GitHubCredentialSummary
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.git_hub_credential_summary import GitHubCredentialSummary  # noqa: PLC0415

        id = str(self.id)

        app = str(self.app)

        full_name = self.full_name

        owner = self.owner

        name = self.name

        html_url = self.html_url

        is_private = self.is_private

        show_in_catalog = self.show_in_catalog

        is_primary = self.is_primary

        catalog_link_id: None | str
        if isinstance(self.catalog_link_id, UUID):
            catalog_link_id = str(self.catalog_link_id)
        else:
            catalog_link_id = self.catalog_link_id

        description = self.description

        default_branch = self.default_branch

        language = self.language

        license_ = self.license_

        topics = self.topics

        stars = self.stars

        forks = self.forks

        open_issues = self.open_issues

        latest_release = self.latest_release

        latest_release_url = self.latest_release_url

        pushed_at: None | str
        if isinstance(self.pushed_at, datetime.datetime):
            pushed_at = self.pushed_at.isoformat()
        else:
            pushed_at = self.pushed_at

        has_issues = self.has_issues

        can_create_issues = self.can_create_issues

        last_synced_at: None | str
        if isinstance(self.last_synced_at, datetime.datetime):
            last_synced_at = self.last_synced_at.isoformat()
        else:
            last_synced_at = self.last_synced_at

        last_sync_error = self.last_sync_error

        webhook_active = self.webhook_active

        credential = self.credential.to_dict()

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "full_name": full_name,
                "owner": owner,
                "name": name,
                "html_url": html_url,
                "is_private": is_private,
                "show_in_catalog": show_in_catalog,
                "is_primary": is_primary,
                "catalog_link_id": catalog_link_id,
                "description": description,
                "default_branch": default_branch,
                "language": language,
                "license": license_,
                "topics": topics,
                "stars": stars,
                "forks": forks,
                "open_issues": open_issues,
                "latest_release": latest_release,
                "latest_release_url": latest_release_url,
                "pushed_at": pushed_at,
                "has_issues": has_issues,
                "can_create_issues": can_create_issues,
                "last_synced_at": last_synced_at,
                "last_sync_error": last_sync_error,
                "webhook_active": webhook_active,
                "credential": credential,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.git_hub_credential_summary import GitHubCredentialSummary  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        full_name = d.pop("full_name")

        owner = d.pop("owner")

        name = d.pop("name")

        html_url = d.pop("html_url")

        is_private = d.pop("is_private")

        show_in_catalog = d.pop("show_in_catalog")

        is_primary = d.pop("is_primary")

        def _parse_catalog_link_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                catalog_link_id_type_0 = UUID(data)

                return catalog_link_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        catalog_link_id = _parse_catalog_link_id(d.pop("catalog_link_id"))

        description = d.pop("description")

        default_branch = d.pop("default_branch")

        language = d.pop("language")

        license_ = d.pop("license")

        topics = d.pop("topics")

        stars = d.pop("stars")

        forks = d.pop("forks")

        open_issues = d.pop("open_issues")

        latest_release = d.pop("latest_release")

        latest_release_url = d.pop("latest_release_url")

        def _parse_pushed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pushed_at_type_0 = datetime.datetime.fromisoformat(data)

                return pushed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        pushed_at = _parse_pushed_at(d.pop("pushed_at"))

        has_issues = d.pop("has_issues")

        can_create_issues = d.pop("can_create_issues")

        def _parse_last_synced_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_synced_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_synced_at = _parse_last_synced_at(d.pop("last_synced_at"))

        last_sync_error = d.pop("last_sync_error")

        webhook_active = d.pop("webhook_active")

        credential = GitHubCredentialSummary.from_dict(d.pop("credential"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        git_hub_repository = cls(
            id=id,
            app=app,
            full_name=full_name,
            owner=owner,
            name=name,
            html_url=html_url,
            is_private=is_private,
            show_in_catalog=show_in_catalog,
            is_primary=is_primary,
            catalog_link_id=catalog_link_id,
            description=description,
            default_branch=default_branch,
            language=language,
            license_=license_,
            topics=topics,
            stars=stars,
            forks=forks,
            open_issues=open_issues,
            latest_release=latest_release,
            latest_release_url=latest_release_url,
            pushed_at=pushed_at,
            has_issues=has_issues,
            can_create_issues=can_create_issues,
            last_synced_at=last_synced_at,
            last_sync_error=last_sync_error,
            webhook_active=webhook_active,
            credential=credential,
            created_at=created_at,
        )

        git_hub_repository.additional_properties = d
        return git_hub_repository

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
