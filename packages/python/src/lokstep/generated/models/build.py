from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.component_enum import check_component_enum
from ..models.component_enum import ComponentEnum
from ..models.deployment_type_enum import check_deployment_type_enum
from ..models.deployment_type_enum import DeploymentTypeEnum
from ..models.platform_enum import check_platform_enum
from ..models.platform_enum import PlatformEnum
from ..models.track_enum import check_track_enum
from ..models.track_enum import TrackEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="Build")


@_attrs_define
class Build:
    """
    Attributes:
        id (UUID):
        app (UUID):
        version_number (str):
        release_notes (str):
        release_link (str):
        track (TrackEnum): * `stable` - Stable
            * `beta` - Beta
            * `dev` - Development
        platform (PlatformEnum): * `macos_silicon` - MacOSX Silicon
            * `macos_intel` - MacOSX Intel
            * `windows` - Windows
            * `linux_arch` - Linux Arch
            * `linux_deb` - Linux Debian
            * `web` - Web
            * `android` - Android
            * `ios` - iOS
            * `docker` - Docker
        component (ComponentEnum): * `server` - Server
            * `client` - Client
            * `other` - Other
        released_at (datetime.datetime):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        checksum (str):
        deployment_type (DeploymentTypeEnum | Unset): * `self_hosted` - Self-Hosted
            * `local` - Local
            * `app_store` - App Store
        download_links (list[str] | Unset):
    """

    id: UUID
    app: UUID
    version_number: str
    release_notes: str
    release_link: str
    track: TrackEnum
    platform: PlatformEnum
    component: ComponentEnum
    released_at: datetime.datetime
    created_at: datetime.datetime
    updated_at: datetime.datetime
    checksum: str
    deployment_type: DeploymentTypeEnum | Unset = UNSET
    download_links: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        version_number = self.version_number

        release_notes = self.release_notes

        release_link = self.release_link

        track: str = self.track

        platform: str = self.platform

        component: str = self.component

        released_at = self.released_at.isoformat()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        checksum = self.checksum

        deployment_type: str | Unset = UNSET
        if not isinstance(self.deployment_type, Unset):
            deployment_type = self.deployment_type

        download_links: list[str] | Unset = UNSET
        if not isinstance(self.download_links, Unset):
            download_links = self.download_links

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "version_number": version_number,
                "release_notes": release_notes,
                "release_link": release_link,
                "track": track,
                "platform": platform,
                "component": component,
                "released_at": released_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "checksum": checksum,
            }
        )
        if deployment_type is not UNSET:
            field_dict["deployment_type"] = deployment_type
        if download_links is not UNSET:
            field_dict["download_links"] = download_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        version_number = d.pop("version_number")

        release_notes = d.pop("release_notes")

        release_link = d.pop("release_link")

        track = check_track_enum(d.pop("track"))

        platform = check_platform_enum(d.pop("platform"))

        component = check_component_enum(d.pop("component"))

        released_at = datetime.datetime.fromisoformat(d.pop("released_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        checksum = d.pop("checksum")

        _deployment_type = d.pop("deployment_type", UNSET)
        deployment_type: DeploymentTypeEnum | Unset
        if isinstance(_deployment_type, Unset):
            deployment_type = UNSET
        else:
            deployment_type = check_deployment_type_enum(_deployment_type)

        download_links = cast(list[str], d.pop("download_links", UNSET))

        build = cls(
            id=id,
            app=app,
            version_number=version_number,
            release_notes=release_notes,
            release_link=release_link,
            track=track,
            platform=platform,
            component=component,
            released_at=released_at,
            created_at=created_at,
            updated_at=updated_at,
            checksum=checksum,
            deployment_type=deployment_type,
            download_links=download_links,
        )

        build.additional_properties = d
        return build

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
