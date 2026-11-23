from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.component_enum import check_component_enum
from ..models.component_enum import ComponentEnum
from ..models.track_enum import check_track_enum
from ..models.track_enum import TrackEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID


T = TypeVar("T", bound="PatchedBuildReleaseNotesUpdateRequest")


@_attrs_define
class PatchedBuildReleaseNotesUpdateRequest:
    """Update the release notes of every build sharing a version and component within one app.

    Attributes:
        app (UUID | Unset):
        version_number (str | Unset):
        component (ComponentEnum | Unset): * `server` - Server
            * `client` - Client
            * `other` - Other
        track (TrackEnum | Unset): * `stable` - Stable
            * `beta` - Beta
            * `dev` - Development
        release_notes (str | Unset):
    """

    app: UUID | Unset = UNSET
    version_number: str | Unset = UNSET
    component: ComponentEnum | Unset = UNSET
    track: TrackEnum | Unset = UNSET
    release_notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app: str | Unset = UNSET
        if not isinstance(self.app, Unset):
            app = str(self.app)

        version_number = self.version_number

        component: str | Unset = UNSET
        if not isinstance(self.component, Unset):
            component = self.component

        track: str | Unset = UNSET
        if not isinstance(self.track, Unset):
            track = self.track

        release_notes = self.release_notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app is not UNSET:
            field_dict["app"] = app
        if version_number is not UNSET:
            field_dict["version_number"] = version_number
        if component is not UNSET:
            field_dict["component"] = component
        if track is not UNSET:
            field_dict["track"] = track
        if release_notes is not UNSET:
            field_dict["release_notes"] = release_notes

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.app, Unset):
            files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.version_number, Unset):
            files.append(
                ("version_number", (None, str(self.version_number).encode(), "text/plain"))
            )

        if not isinstance(self.component, Unset):
            files.append(("component", (None, str(self.component).encode(), "text/plain")))

        if not isinstance(self.track, Unset):
            files.append(("track", (None, str(self.track).encode(), "text/plain")))

        if not isinstance(self.release_notes, Unset):
            files.append(("release_notes", (None, str(self.release_notes).encode(), "text/plain")))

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

        _component = d.pop("component", UNSET)
        component: ComponentEnum | Unset
        if isinstance(_component, Unset):
            component = UNSET
        else:
            component = check_component_enum(_component)

        _track = d.pop("track", UNSET)
        track: TrackEnum | Unset
        if isinstance(_track, Unset):
            track = UNSET
        else:
            track = check_track_enum(_track)

        release_notes = d.pop("release_notes", UNSET)

        patched_build_release_notes_update_request = cls(
            app=app,
            version_number=version_number,
            component=component,
            track=track,
            release_notes=release_notes,
        )

        patched_build_release_notes_update_request.additional_properties = d
        return patched_build_release_notes_update_request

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
