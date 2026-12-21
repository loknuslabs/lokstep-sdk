from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.component_enum import ComponentEnum, check_component_enum
from ..models.deployment_type_enum import DeploymentTypeEnum, check_deployment_type_enum
from ..models.platform_enum import PlatformEnum, check_platform_enum
from ..models.track_enum import TrackEnum, check_track_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="BuildRequest")


@_attrs_define
class BuildRequest:
    """
    Attributes:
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
            * `linux` - Linux
        component (ComponentEnum): * `server` - Server
            * `client` - Client
            * `other` - Other
        checksum (str):
        deployment_type (DeploymentTypeEnum | Unset): * `self_hosted` - Self-Hosted
            * `local` - Local
            * `app_store` - App Store
        download_links (list[str] | Unset):
        link (None | str | Unset):
        distribution (None | str | Unset):
        architecture (str | Unset):
    """

    app: UUID
    version_number: str
    release_notes: str
    release_link: str
    track: TrackEnum
    platform: PlatformEnum
    component: ComponentEnum
    checksum: str
    deployment_type: DeploymentTypeEnum | Unset = UNSET
    download_links: list[str] | Unset = UNSET
    link: None | str | Unset = UNSET
    distribution: None | str | Unset = UNSET
    architecture: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app = str(self.app)

        version_number = self.version_number

        release_notes = self.release_notes

        release_link = self.release_link

        track: str = self.track

        platform: str = self.platform

        component: str = self.component

        checksum = self.checksum

        deployment_type: str | Unset = UNSET
        if not isinstance(self.deployment_type, Unset):
            deployment_type = self.deployment_type

        download_links: list[str] | Unset = UNSET
        if not isinstance(self.download_links, Unset):
            download_links = self.download_links

        link: None | str | Unset
        if isinstance(self.link, Unset):
            link = UNSET
        else:
            link = self.link

        distribution: None | str | Unset
        if isinstance(self.distribution, Unset):
            distribution = UNSET
        else:
            distribution = self.distribution

        architecture = self.architecture

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app": app,
                "version_number": version_number,
                "release_notes": release_notes,
                "release_link": release_link,
                "track": track,
                "platform": platform,
                "component": component,
                "checksum": checksum,
            }
        )
        if deployment_type is not UNSET:
            field_dict["deployment_type"] = deployment_type
        if download_links is not UNSET:
            field_dict["download_links"] = download_links
        if link is not UNSET:
            field_dict["link"] = link
        if distribution is not UNSET:
            field_dict["distribution"] = distribution
        if architecture is not UNSET:
            field_dict["architecture"] = architecture

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("app", (None, str(self.app), "text/plain")))

        files.append(("version_number", (None, str(self.version_number).encode(), "text/plain")))

        files.append(("release_notes", (None, str(self.release_notes).encode(), "text/plain")))

        files.append(("release_link", (None, str(self.release_link).encode(), "text/plain")))

        files.append(("track", (None, str(self.track).encode(), "text/plain")))

        files.append(("platform", (None, str(self.platform).encode(), "text/plain")))

        files.append(("component", (None, str(self.component).encode(), "text/plain")))

        files.append(("checksum", (None, str(self.checksum).encode(), "text/plain")))

        if not isinstance(self.deployment_type, Unset):
            files.append(
                ("deployment_type", (None, str(self.deployment_type).encode(), "text/plain"))
            )

        if not isinstance(self.download_links, Unset):
            for download_links_item_element in self.download_links:
                files.append(
                    (
                        "download_links",
                        (None, str(download_links_item_element).encode(), "text/plain"),
                    )
                )

        if not isinstance(self.link, Unset):
            if isinstance(self.link, str):
                files.append(("link", (None, str(self.link).encode(), "text/plain")))
            else:
                files.append(("link", (None, str(self.link).encode(), "text/plain")))

        if not isinstance(self.distribution, Unset):
            if isinstance(self.distribution, str):
                files.append(
                    ("distribution", (None, str(self.distribution).encode(), "text/plain"))
                )
            else:
                files.append(
                    ("distribution", (None, str(self.distribution).encode(), "text/plain"))
                )

        if not isinstance(self.architecture, Unset):
            files.append(("architecture", (None, str(self.architecture).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app = UUID(d.pop("app"))

        version_number = d.pop("version_number")

        release_notes = d.pop("release_notes")

        release_link = d.pop("release_link")

        track = check_track_enum(d.pop("track"))

        platform = check_platform_enum(d.pop("platform"))

        component = check_component_enum(d.pop("component"))

        checksum = d.pop("checksum")

        _deployment_type = d.pop("deployment_type", UNSET)
        deployment_type: DeploymentTypeEnum | Unset
        if isinstance(_deployment_type, Unset):
            deployment_type = UNSET
        else:
            deployment_type = check_deployment_type_enum(_deployment_type)

        download_links = cast(list[str], d.pop("download_links", UNSET))

        def _parse_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        link = _parse_link(d.pop("link", UNSET))

        def _parse_distribution(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        distribution = _parse_distribution(d.pop("distribution", UNSET))

        architecture = d.pop("architecture", UNSET)

        build_request = cls(
            app=app,
            version_number=version_number,
            release_notes=release_notes,
            release_link=release_link,
            track=track,
            platform=platform,
            component=component,
            checksum=checksum,
            deployment_type=deployment_type,
            download_links=download_links,
            link=link,
            distribution=distribution,
            architecture=architecture,
        )

        build_request.additional_properties = d
        return build_request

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
