from __future__ import annotations

import json
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.terms_confirmation_request import TermsConfirmationRequest


T = TypeVar("T", bound="RegisterUserRequest")


@_attrs_define
class RegisterUserRequest:
    """Registration payload. ``app`` and ``invitation_token`` feed the registration gate; ``terms`` is recorded apart.

    None of the three is stored on the account.

        Attributes:
            password (str):
            email (str):
            first_name (str | Unset):
            last_name (str | Unset):
            app (None | Unset | UUID): Application the user is registering for. Its registration mode decides if
                registration is allowed.
            invitation_token (str | Unset): Beta invitation token from the invitation email. Required when the application
                is in beta mode.
            terms (None | TermsConfirmationRequest | Unset): Acceptance of the current terms. Without it the account works,
                but gets no usable license.
    """

    password: str
    email: str
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    app: None | Unset | UUID = UNSET
    invitation_token: str | Unset = UNSET
    terms: None | TermsConfirmationRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.terms_confirmation_request import TermsConfirmationRequest  # noqa: PLC0415

        password = self.password

        email = self.email

        first_name = self.first_name

        last_name = self.last_name

        app: None | str | Unset
        if isinstance(self.app, Unset):
            app = UNSET
        elif isinstance(self.app, UUID):
            app = str(self.app)
        else:
            app = self.app

        invitation_token = self.invitation_token

        terms: dict[str, Any] | None | Unset
        if isinstance(self.terms, Unset):
            terms = UNSET
        elif isinstance(self.terms, TermsConfirmationRequest):
            terms = self.terms.to_dict()
        else:
            terms = self.terms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "password": password,
                "email": email,
            }
        )
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if app is not UNSET:
            field_dict["app"] = app
        if invitation_token is not UNSET:
            field_dict["invitation_token"] = invitation_token
        if terms is not UNSET:
            field_dict["terms"] = terms

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("password", (None, str(self.password).encode(), "text/plain")))

        files.append(("email", (None, str(self.email).encode(), "text/plain")))

        if not isinstance(self.first_name, Unset):
            files.append(("first_name", (None, str(self.first_name).encode(), "text/plain")))

        if not isinstance(self.last_name, Unset):
            files.append(("last_name", (None, str(self.last_name).encode(), "text/plain")))

        if not isinstance(self.app, Unset):
            if isinstance(self.app, UUID):
                files.append(("app", (None, str(self.app), "text/plain")))
            else:
                files.append(("app", (None, str(self.app).encode(), "text/plain")))

        if not isinstance(self.invitation_token, Unset):
            files.append(
                ("invitation_token", (None, str(self.invitation_token).encode(), "text/plain"))
            )

        if not isinstance(self.terms, Unset):
            if self.terms is None:
                files.append(("terms", (None, str(self.terms).encode(), "text/plain")))
            else:
                files.append(
                    ("terms", (None, json.dumps(self.terms.to_dict()).encode(), "application/json"))
                )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.terms_confirmation_request import TermsConfirmationRequest  # noqa: PLC0415

        d = dict(src_dict)
        password = d.pop("password")

        email = d.pop("email")

        first_name = d.pop("first_name", UNSET)

        last_name = d.pop("last_name", UNSET)

        def _parse_app(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                app_type_0 = UUID(data)

                return app_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        app = _parse_app(d.pop("app", UNSET))

        invitation_token = d.pop("invitation_token", UNSET)

        def _parse_terms(data: object) -> None | TermsConfirmationRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                terms_type_1 = TermsConfirmationRequest.from_dict(data)

                return terms_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TermsConfirmationRequest | Unset, data)

        terms = _parse_terms(d.pop("terms", UNSET))

        register_user_request = cls(
            password=password,
            email=email,
            first_name=first_name,
            last_name=last_name,
            app=app,
            invitation_token=invitation_token,
            terms=terms,
        )

        register_user_request.additional_properties = d
        return register_user_request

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
