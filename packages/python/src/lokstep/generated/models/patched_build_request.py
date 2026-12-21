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

T = TypeVar("T", bound="PatchedBuildRequest")


@_attrs_define
class PatchedBuildRequest:
    """
    Attributes:
        app (UUID | Unset):
        version_number (str | Unset):
        release_notes (str | Unset):
        release_link (str | Unset):
        track (TrackEnum | Unset): * `stable` - Stable
            * `beta` - Beta
            * `dev` - Development
        platform (PlatformEnum | Unset): * `macos_silicon` - MacOSX Silicon
            * `macos_intel` - MacOSX Intel
            * `windows` - Windows
            * `linux_arch` - Linux Arch
            * `linux_deb` - Linux Debian
            * `web` - Web
            * `android` - Android
            * `ios` - iOS
            * `docker` - Docker
            * `linux` - Linux
        deployment_type (DeploymentTypeEnum | Unset): * `self_hosted` - Self-Hosted
            * `local` - Local
            * `app_store` - App Store
        component (ComponentEnum | Unset): * `server` - Server
            * `client` - Client
            * `other` - Other
        download_links (list[str] | Unset):
        checksum (str | Unset):
        link (None | str | Unset):
        distribution (None | str | Unset):
        architecture (str | Unset):
    """

    app: UUID | Unset = UNSET
    version_number: str | Unset = UNSET
    release_notes: str | Unset = UNSET
    release_link: str | Unset = UNSET
    track: TrackEnum | Unset = UNSET
    platform: PlatformEnum | Unset = UNSET
    deployment_type: DeploymentTypeEnum | Unset = UNSET
    component: ComponentEnum | Unset = UNSET
    download_links: list[str] | Unset = UNSET
    checksum: str | Unset = UNSET
    link: None | str | Unset = UNSET
    distribution: None | str | Unset = UNSET
    architecture: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        version_number = self.version_number

        release_notes = self.release_notes

        release_link = self.release_link

        track: str | Unset = UNSET
        if not isinstance(self.track, Unset):
            track = self.track

        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform

        deployment_type: str | Unset = UNSET
        if not isinstance(self.deployment_type, Unset):
            deployment_type = self.deployment_type

        component: str | Unset = UNSET
        if not isinstance(self.component, Unset):
            component = self.component

        download_links: list[str] | Unset = UNSET
        if not isinstance(self.download_links, Unset):
            download_links = self.download_links

        checksum = self.checksum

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
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if version_number is not UNSET:
            field_dict["version_number"] = version_number
        if release_notes is not UNSET:
            field_dict["release_notes"] = release_notes
        if release_link is not UNSET:
            field_dict["release_link"] = release_link
        if track is not UNSET:
            field_dict["track"] = track
        if platform is not UNSET:
            field_dict["platform"] = platform
        if deployment_type is not UNSET:
            field_dict["deployment_type"] = deployment_type
        if component is not UNSET:
            field_dict["component"] = component
        if download_links is not UNSET:
            field_dict["download_links"] = download_links
        if checksum is not UNSET:
            field_dict["checksum"] = checksum
        if link is not UNSET:
            field_dict["link"] = link
        if distribution is not UNSET:
            field_dict["distribution"] = distribution
        if architecture is not UNSET:
            field_dict["architecture"] = architecture

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.version_number, Unset):
            files.append(
                ("version_number", (None, str(self.version_number).encode(), "text/plain"))
            )

        if not isinstance(self.release_notes, Unset):
            files.append(("release_notes", (None, str(self.release_notes).encode(), "text/plain")))

        if not isinstance(self.release_link, Unset):
            files.append(("release_link", (None, str(self.release_link).encode(), "text/plain")))

        if not isinstance(self.track, Unset):
            files.append(("track", (None, str(self.track).encode(), "text/plain")))

        if not isinstance(self.platform, Unset):
            files.append(("platform", (None, str(self.platform).encode(), "text/plain")))

        if not isinstance(self.deployment_type, Unset):
            files.append(
                ("deployment_type", (None, str(self.deployment_type).encode(), "text/plain"))
            )

        if not isinstance(self.component, Unset):
            files.append(("component", (None, str(self.component).encode(), "text/plain")))

        if not isinstance(self.download_links, Unset):
            for download_links_item_element in self.download_links:
                files.append(
                    (
                        "download_links",
                        (None, str(download_links_item_element).encode(), "text/plain"),
                    )
                )

        if not isinstance(self.checksum, Unset):
            files.append(("checksum", (None, str(self.checksum).encode(), "text/plain")))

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
        _app = d.pop("app", UNSET)
        app: UUID | Unset
        if isinstance(_app, Unset):
            app = UNSET
        else:
            app = UUID(_app)

        version_number = d.pop("version_number", UNSET)

        release_notes = d.pop("release_notes", UNSET)

        release_link = d.pop("release_link", UNSET)

        _track = d.pop("track", UNSET)
        track: TrackEnum | Unset
        if isinstance(_track, Unset):
            track = UNSET
        else:
            track = check_track_enum(_track)

        _platform = d.pop("platform", UNSET)
        platform: PlatformEnum | Unset
        if isinstance(_platform, Unset):
            platform = UNSET
        else:
            platform = check_platform_enum(_platform)

        _deployment_type = d.pop("deployment_type", UNSET)
        deployment_type: DeploymentTypeEnum | Unset
        if isinstance(_deployment_type, Unset):
            deployment_type = UNSET
        else:
            deployment_type = check_deployment_type_enum(_deployment_type)

        _component = d.pop("component", UNSET)
        component: ComponentEnum | Unset
        if isinstance(_component, Unset):
            component = UNSET
        else:
            component = check_component_enum(_component)

        download_links = cast(list[str], d.pop("download_links", UNSET))

        checksum = d.pop("checksum", UNSET)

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

        patched_build_request = cls(
            app=app,
            version_number=version_number,
            release_notes=release_notes,
            release_link=release_link,
            track=track,
            platform=platform,
            deployment_type=deployment_type,
            component=component,
            download_links=download_links,
            checksum=checksum,
            link=link,
            distribution=distribution,
            architecture=architecture,
        )

        patched_build_request.additional_properties = d
        return patched_build_request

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
