from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime


T = TypeVar("T", bound="PublicGitHubRepository")


@_attrs_define
class PublicGitHubRepository:
    """Repository details that are safe to show on the public catalog.

    It never includes credentials, webhook data, sync errors, issue data or internal ids.

        Attributes:
            full_name (str):
            html_url (str):
            description (str):
            language (str):
            license_ (str):
            topics (Any):
            stars (int):
            forks (int):
            open_issues (int):
            default_branch (str):
            latest_release (str):
            latest_release_url (str):
            pushed_at (datetime.datetime | None):
            is_private (bool):
    """

    full_name: str
    html_url: str
    description: str
    language: str
    license_: str
    topics: Any
    stars: int
    forks: int
    open_issues: int
    default_branch: str
    latest_release: str
    latest_release_url: str
    pushed_at: datetime.datetime | None
    is_private: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        full_name = self.full_name

        html_url = self.html_url

        description = self.description

        language = self.language

        license_ = self.license_

        topics = self.topics

        stars = self.stars

        forks = self.forks

        open_issues = self.open_issues

        default_branch = self.default_branch

        latest_release = self.latest_release

        latest_release_url = self.latest_release_url

        pushed_at: None | str
        if isinstance(self.pushed_at, datetime.datetime):
            pushed_at = self.pushed_at.isoformat()
        else:
            pushed_at = self.pushed_at

        is_private = self.is_private

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "full_name": full_name,
                "html_url": html_url,
                "description": description,
                "language": language,
                "license": license_,
                "topics": topics,
                "stars": stars,
                "forks": forks,
                "open_issues": open_issues,
                "default_branch": default_branch,
                "latest_release": latest_release,
                "latest_release_url": latest_release_url,
                "pushed_at": pushed_at,
                "is_private": is_private,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        full_name = d.pop("full_name")

        html_url = d.pop("html_url")

        description = d.pop("description")

        language = d.pop("language")

        license_ = d.pop("license")

        topics = d.pop("topics")

        stars = d.pop("stars")

        forks = d.pop("forks")

        open_issues = d.pop("open_issues")

        default_branch = d.pop("default_branch")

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

        is_private = d.pop("is_private")

        public_git_hub_repository = cls(
            full_name=full_name,
            html_url=html_url,
            description=description,
            language=language,
            license_=license_,
            topics=topics,
            stars=stars,
            forks=forks,
            open_issues=open_issues,
            default_branch=default_branch,
            latest_release=latest_release,
            latest_release_url=latest_release_url,
            pushed_at=pushed_at,
            is_private=is_private,
        )

        public_git_hub_repository.additional_properties = d
        return public_git_hub_repository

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
