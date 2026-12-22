from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.build_status_enum import BuildStatusEnum, check_build_status_enum
from ..models.component_enum import ComponentEnum, check_component_enum
from ..models.platform_enum import PlatformEnum, check_platform_enum
from ..models.track_enum import TrackEnum, check_track_enum

T = TypeVar("T", bound="CIBuild")


@_attrs_define
class CIBuild:
    """The build record returned by ``register``.

    Attributes:
        id (UUID):
        app (UUID):
        version_number (str):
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
        distribution (None | str):
        architecture (str):
        component (ComponentEnum): * `server` - Server
            * `client` - Client
            * `other` - Other
        status (BuildStatusEnum): * `prepared` - Prepared
            * `finalized` - Finalized
            * `registered` - Registered
            * `abandoned` - Abandoned
            * `revoked` - Revoked
        checksum (str):
        image_repository (str):
        image_digest (None | str):
        image_index_digest (str):
        artifact_sha256 (None | str):
        release_link (str):
        release_notes (str):
        download_links (Any):
        auth_method (str):
        source_repository (str):
        source_ref (str):
        source_sha (str):
        workflow (str):
        run_id (str):
        promoted_from (None | UUID):
        released_at (datetime.datetime):
        created_at (datetime.datetime):
    """

    id: UUID
    app: UUID
    version_number: str
    track: TrackEnum
    platform: PlatformEnum
    distribution: None | str
    architecture: str
    component: ComponentEnum
    status: BuildStatusEnum
    checksum: str
    image_repository: str
    image_digest: None | str
    image_index_digest: str
    artifact_sha256: None | str
    release_link: str
    release_notes: str
    download_links: Any
    auth_method: str
    source_repository: str
    source_ref: str
    source_sha: str
    workflow: str
    run_id: str
    promoted_from: None | UUID
    released_at: datetime.datetime
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        version_number = self.version_number

        track: str = self.track

        platform: str = self.platform

        distribution: None | str
        distribution = self.distribution

        architecture = self.architecture

        component: str = self.component

        status: str = self.status

        checksum = self.checksum

        image_repository = self.image_repository

        image_digest: None | str
        image_digest = self.image_digest

        image_index_digest = self.image_index_digest

        artifact_sha256: None | str
        artifact_sha256 = self.artifact_sha256

        release_link = self.release_link

        release_notes = self.release_notes

        download_links = self.download_links

        auth_method = self.auth_method

        source_repository = self.source_repository

        source_ref = self.source_ref

        source_sha = self.source_sha

        workflow = self.workflow

        run_id = self.run_id

        promoted_from: None | str
        if isinstance(self.promoted_from, UUID):
            promoted_from = str(self.promoted_from)
        else:
            promoted_from = self.promoted_from

        released_at = self.released_at.isoformat()

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "version_number": version_number,
                "track": track,
                "platform": platform,
                "distribution": distribution,
                "architecture": architecture,
                "component": component,
                "status": status,
                "checksum": checksum,
                "image_repository": image_repository,
                "image_digest": image_digest,
                "image_index_digest": image_index_digest,
                "artifact_sha256": artifact_sha256,
                "release_link": release_link,
                "release_notes": release_notes,
                "download_links": download_links,
                "auth_method": auth_method,
                "source_repository": source_repository,
                "source_ref": source_ref,
                "source_sha": source_sha,
                "workflow": workflow,
                "run_id": run_id,
                "promoted_from": promoted_from,
                "released_at": released_at,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        version_number = d.pop("version_number")

        track = check_track_enum(d.pop("track"))

        platform = check_platform_enum(d.pop("platform"))

        def _parse_distribution(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        distribution = _parse_distribution(d.pop("distribution"))

        architecture = d.pop("architecture")

        component = check_component_enum(d.pop("component"))

        status = check_build_status_enum(d.pop("status"))

        checksum = d.pop("checksum")

        image_repository = d.pop("image_repository")

        def _parse_image_digest(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        image_digest = _parse_image_digest(d.pop("image_digest"))

        image_index_digest = d.pop("image_index_digest")

        def _parse_artifact_sha256(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        artifact_sha256 = _parse_artifact_sha256(d.pop("artifact_sha256"))

        release_link = d.pop("release_link")

        release_notes = d.pop("release_notes")

        download_links = d.pop("download_links")

        auth_method = d.pop("auth_method")

        source_repository = d.pop("source_repository")

        source_ref = d.pop("source_ref")

        source_sha = d.pop("source_sha")

        workflow = d.pop("workflow")

        run_id = d.pop("run_id")

        def _parse_promoted_from(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                promoted_from_type_0 = UUID(data)

                return promoted_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        promoted_from = _parse_promoted_from(d.pop("promoted_from"))

        released_at = datetime.datetime.fromisoformat(d.pop("released_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        ci_build = cls(
            id=id,
            app=app,
            version_number=version_number,
            track=track,
            platform=platform,
            distribution=distribution,
            architecture=architecture,
            component=component,
            status=status,
            checksum=checksum,
            image_repository=image_repository,
            image_digest=image_digest,
            image_index_digest=image_index_digest,
            artifact_sha256=artifact_sha256,
            release_link=release_link,
            release_notes=release_notes,
            download_links=download_links,
            auth_method=auth_method,
            source_repository=source_repository,
            source_ref=source_ref,
            source_sha=source_sha,
            workflow=workflow,
            run_id=run_id,
            promoted_from=promoted_from,
            released_at=released_at,
            created_at=created_at,
        )

        ci_build.additional_properties = d
        return ci_build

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
