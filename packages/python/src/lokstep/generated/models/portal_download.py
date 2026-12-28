from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.component_enum import ComponentEnum, check_component_enum
from ..models.deployment_type_enum import DeploymentTypeEnum, check_deployment_type_enum
from ..models.platform_enum import PlatformEnum, check_platform_enum
from ..models.track_enum import TrackEnum, check_track_enum

T = TypeVar("T", bound="PortalDownload")


@_attrs_define
class PortalDownload:
    """
    Attributes:
        id (UUID):
        version_number (str):
        release_notes (str):
        release_link (str):
        platform (PlatformEnum): * `macos_silicon` - MacOSX Silicon
            * `macos_intel` - MacOSX Intel
            * `windows` - Windows
            * `linux_arch` - Linux Arch
            * `linux_deb` - Linux Debian
            * `web` - Web
            * `android` - Android
            * `ios` - iOS
            * `docker` - Docker
            * `linux` - Linux
        deployment_type (DeploymentTypeEnum): * `self_hosted` - Self-Hosted
            * `local` - Local
            * `app_store` - App Store
        component (ComponentEnum): * `server` - Server
            * `client` - Client
            * `other` - Other
        released_at (datetime.datetime):
        download_links (Any):
        checksum (str):
        track (TrackEnum): * `stable` - Stable
            * `beta` - Beta
            * `dev` - Development
        architecture (str):
    """

    id: UUID
    version_number: str
    release_notes: str
    release_link: str
    platform: PlatformEnum
    deployment_type: DeploymentTypeEnum
    component: ComponentEnum
    released_at: datetime.datetime
    download_links: Any
    checksum: str
    track: TrackEnum
    architecture: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        version_number = self.version_number

        release_notes = self.release_notes

        release_link = self.release_link

        platform: str = self.platform

        deployment_type: str = self.deployment_type

        component: str = self.component

        released_at = self.released_at.isoformat()

        download_links = self.download_links

        checksum = self.checksum

        track: str = self.track

        architecture = self.architecture

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "version_number": version_number,
                "release_notes": release_notes,
                "release_link": release_link,
                "platform": platform,
                "deployment_type": deployment_type,
                "component": component,
                "released_at": released_at,
                "download_links": download_links,
                "checksum": checksum,
                "track": track,
                "architecture": architecture,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        version_number = d.pop("version_number")

        release_notes = d.pop("release_notes")

        release_link = d.pop("release_link")

        platform = check_platform_enum(d.pop("platform"))

        deployment_type = check_deployment_type_enum(d.pop("deployment_type"))

        component = check_component_enum(d.pop("component"))

        released_at = datetime.datetime.fromisoformat(d.pop("released_at"))

        download_links = d.pop("download_links")

        checksum = d.pop("checksum")

        track = check_track_enum(d.pop("track"))

        architecture = d.pop("architecture")

        portal_download = cls(
            id=id,
            version_number=version_number,
            release_notes=release_notes,
            release_link=release_link,
            platform=platform,
            deployment_type=deployment_type,
            component=component,
            released_at=released_at,
            download_links=download_links,
            checksum=checksum,
            track=track,
            architecture=architecture,
        )

        portal_download.additional_properties = d
        return portal_download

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
