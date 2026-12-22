from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="RegisterBuildRequestRequest")


@_attrs_define
class RegisterBuildRequestRequest:
    """What a finalized build produced. A ``docker`` build needs ``image_repository`` and ``image_digest``; an
    ``electron`` or ``play`` build needs ``artifact_sha256`` and at least one download link. The build's own
    distribution decides; the body does not carry it.

        Attributes:
            release_link (str):
            image_repository (str | Unset): docker builds only, and required for them.
            image_digest (str | Unset): docker builds only, and required for them.
            image_index_digest (None | str | Unset): docker builds only.
            artifact_sha256 (str | Unset): SHA-256 of the build's main artifact. electron and play builds only, and required
                for them.
            release_notes (str | Unset):  Default: ''.
            download_links (list[str] | Unset): At least one for electron and play builds.
    """

    release_link: str
    image_repository: str | Unset = UNSET
    image_digest: str | Unset = UNSET
    image_index_digest: None | str | Unset = UNSET
    artifact_sha256: str | Unset = UNSET
    release_notes: str | Unset = ""
    download_links: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        release_link = self.release_link

        image_repository = self.image_repository

        image_digest = self.image_digest

        image_index_digest: None | str | Unset
        if isinstance(self.image_index_digest, Unset):
            image_index_digest = UNSET
        else:
            image_index_digest = self.image_index_digest

        artifact_sha256 = self.artifact_sha256

        release_notes = self.release_notes

        download_links: list[str] | Unset = UNSET
        if not isinstance(self.download_links, Unset):
            download_links = self.download_links

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "release_link": release_link,
            }
        )
        if image_repository is not UNSET:
            field_dict["image_repository"] = image_repository
        if image_digest is not UNSET:
            field_dict["image_digest"] = image_digest
        if image_index_digest is not UNSET:
            field_dict["image_index_digest"] = image_index_digest
        if artifact_sha256 is not UNSET:
            field_dict["artifact_sha256"] = artifact_sha256
        if release_notes is not UNSET:
            field_dict["release_notes"] = release_notes
        if download_links is not UNSET:
            field_dict["download_links"] = download_links

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("release_link", (None, str(self.release_link).encode(), "text/plain")))

        if not isinstance(self.image_repository, Unset):
            files.append(
                ("image_repository", (None, str(self.image_repository).encode(), "text/plain"))
            )

        if not isinstance(self.image_digest, Unset):
            files.append(("image_digest", (None, str(self.image_digest).encode(), "text/plain")))

        if not isinstance(self.image_index_digest, Unset):
            if isinstance(self.image_index_digest, str):
                files.append(
                    (
                        "image_index_digest",
                        (None, str(self.image_index_digest).encode(), "text/plain"),
                    )
                )
            else:
                files.append(
                    (
                        "image_index_digest",
                        (None, str(self.image_index_digest).encode(), "text/plain"),
                    )
                )

        if not isinstance(self.artifact_sha256, Unset):
            files.append(
                ("artifact_sha256", (None, str(self.artifact_sha256).encode(), "text/plain"))
            )

        if not isinstance(self.release_notes, Unset):
            files.append(("release_notes", (None, str(self.release_notes).encode(), "text/plain")))

        if not isinstance(self.download_links, Unset):
            for download_links_item_element in self.download_links:
                files.append(
                    (
                        "download_links",
                        (None, str(download_links_item_element).encode(), "text/plain"),
                    )
                )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        release_link = d.pop("release_link")

        image_repository = d.pop("image_repository", UNSET)

        image_digest = d.pop("image_digest", UNSET)

        def _parse_image_index_digest(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_index_digest = _parse_image_index_digest(d.pop("image_index_digest", UNSET))

        artifact_sha256 = d.pop("artifact_sha256", UNSET)

        release_notes = d.pop("release_notes", UNSET)

        download_links = cast(list[str], d.pop("download_links", UNSET))

        register_build_request_request = cls(
            release_link=release_link,
            image_repository=image_repository,
            image_digest=image_digest,
            image_index_digest=image_index_digest,
            artifact_sha256=artifact_sha256,
            release_notes=release_notes,
            download_links=download_links,
        )

        register_build_request_request.additional_properties = d
        return register_build_request_request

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
