from __future__ import annotations

import json
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.channel_enum import ChannelEnum, check_channel_enum
from ..models.component_enum import ComponentEnum, check_component_enum
from ..models.distribution_enum import DistributionEnum, check_distribution_enum
from ..models.platform_enum import PlatformEnum, check_platform_enum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.build_metadata_request import BuildMetadataRequest


T = TypeVar("T", bound="PrepareBuildRequestRequest")


@_attrs_define
class PrepareBuildRequestRequest:
    """
    Attributes:
        app_id (UUID):
        version (str):
        channel (ChannelEnum): * `stable` - stable
            * `beta` - beta
            * `dev` - dev
        distribution (DistributionEnum): * `docker` - docker
            * `electron` - electron
            * `play` - play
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
        architecture (str):
        component (ComponentEnum): * `server` - Server
            * `client` - Client
            * `other` - Other
        promoted_from (None | Unset | UUID):
        metadata (BuildMetadataRequest | Unset): Provenance reported by CI. Recorded for CI key builds only; OIDC builds
            take it from the token's claims.
    """

    app_id: UUID
    version: str
    channel: ChannelEnum
    distribution: DistributionEnum
    platform: PlatformEnum
    architecture: str
    component: ComponentEnum
    promoted_from: None | Unset | UUID = UNSET
    metadata: BuildMetadataRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_id = str(self.app_id)

        version = self.version

        channel: str = self.channel

        distribution: str = self.distribution

        platform: str = self.platform

        architecture = self.architecture

        component: str = self.component

        promoted_from: None | str | Unset
        if isinstance(self.promoted_from, Unset):
            promoted_from = UNSET
        elif isinstance(self.promoted_from, UUID):
            promoted_from = str(self.promoted_from)
        else:
            promoted_from = self.promoted_from

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app_id": app_id,
                "version": version,
                "channel": channel,
                "distribution": distribution,
                "platform": platform,
                "architecture": architecture,
                "component": component,
            }
        )
        if promoted_from is not UNSET:
            field_dict["promoted_from"] = promoted_from
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("app_id", (None, str(self.app_id), "text/plain")))

        files.append(("version", (None, str(self.version).encode(), "text/plain")))

        files.append(("channel", (None, str(self.channel).encode(), "text/plain")))

        files.append(("distribution", (None, str(self.distribution).encode(), "text/plain")))

        files.append(("platform", (None, str(self.platform).encode(), "text/plain")))

        files.append(("architecture", (None, str(self.architecture).encode(), "text/plain")))

        files.append(("component", (None, str(self.component).encode(), "text/plain")))

        if not isinstance(self.promoted_from, Unset):
            if isinstance(self.promoted_from, UUID):
                files.append(("promoted_from", (None, str(self.promoted_from), "text/plain")))
            else:
                files.append(
                    ("promoted_from", (None, str(self.promoted_from).encode(), "text/plain"))
                )

        if not isinstance(self.metadata, Unset):
            files.append(
                (
                    "metadata",
                    (None, json.dumps(self.metadata.to_dict()).encode(), "application/json"),
                )
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.build_metadata_request import BuildMetadataRequest  # noqa: PLC0415

        d = dict(src_dict)
        app_id = UUID(d.pop("app_id"))

        version = d.pop("version")

        channel = check_channel_enum(d.pop("channel"))

        distribution = check_distribution_enum(d.pop("distribution"))

        platform = check_platform_enum(d.pop("platform"))

        architecture = d.pop("architecture")

        component = check_component_enum(d.pop("component"))

        def _parse_promoted_from(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                promoted_from_type_0 = UUID(data)

                return promoted_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        promoted_from = _parse_promoted_from(d.pop("promoted_from", UNSET))

        _metadata = d.pop("metadata", UNSET)
        metadata: BuildMetadataRequest | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = BuildMetadataRequest.from_dict(_metadata)

        prepare_build_request_request = cls(
            app_id=app_id,
            version=version,
            channel=channel,
            distribution=distribution,
            platform=platform,
            architecture=architecture,
            component=component,
            promoted_from=promoted_from,
            metadata=metadata,
        )

        prepare_build_request_request.additional_properties = d
        return prepare_build_request_request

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
