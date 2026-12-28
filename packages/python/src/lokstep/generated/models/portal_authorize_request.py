from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="PortalAuthorizeRequest")


@_attrs_define
class PortalAuthorizeRequest:
    """
    Attributes:
        client_id (str):
        redirect_uri (str):
        state (str):
        scope (str):
        response_type (str):
        code_challenge (str):
        code_challenge_method (str):
        end_session (bool | Unset): Sign out of LokStep afterwards, for a sign-in made only for this app. Default:
            False.
    """

    client_id: str
    redirect_uri: str
    state: str
    scope: str
    response_type: str
    code_challenge: str
    code_challenge_method: str
    end_session: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        redirect_uri = self.redirect_uri

        state = self.state

        scope = self.scope

        response_type = self.response_type

        code_challenge = self.code_challenge

        code_challenge_method = self.code_challenge_method

        end_session = self.end_session

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "client_id": client_id,
                "redirect_uri": redirect_uri,
                "state": state,
                "scope": scope,
                "response_type": response_type,
                "code_challenge": code_challenge,
                "code_challenge_method": code_challenge_method,
            }
        )
        if end_session is not UNSET:
            field_dict["end_session"] = end_session

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("client_id", (None, str(self.client_id).encode(), "text/plain")))

        files.append(("redirect_uri", (None, str(self.redirect_uri).encode(), "text/plain")))

        files.append(("state", (None, str(self.state).encode(), "text/plain")))

        files.append(("scope", (None, str(self.scope).encode(), "text/plain")))

        files.append(("response_type", (None, str(self.response_type).encode(), "text/plain")))

        files.append(("code_challenge", (None, str(self.code_challenge).encode(), "text/plain")))

        files.append(
            (
                "code_challenge_method",
                (None, str(self.code_challenge_method).encode(), "text/plain"),
            )
        )

        if not isinstance(self.end_session, Unset):
            files.append(("end_session", (None, str(self.end_session).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_id = d.pop("client_id")

        redirect_uri = d.pop("redirect_uri")

        state = d.pop("state")

        scope = d.pop("scope")

        response_type = d.pop("response_type")

        code_challenge = d.pop("code_challenge")

        code_challenge_method = d.pop("code_challenge_method")

        end_session = d.pop("end_session", UNSET)

        portal_authorize_request = cls(
            client_id=client_id,
            redirect_uri=redirect_uri,
            state=state,
            scope=scope,
            response_type=response_type,
            code_challenge=code_challenge,
            code_challenge_method=code_challenge_method,
            end_session=end_session,
        )

        portal_authorize_request.additional_properties = d
        return portal_authorize_request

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
