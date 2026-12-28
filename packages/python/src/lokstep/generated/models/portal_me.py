from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.portal_me_app import PortalMeApp
    from ..models.terms_status import TermsStatus


T = TypeVar("T", bound="PortalMe")


@_attrs_define
class PortalMe:
    """The signed-in person. Pass the token's app as ``app`` in the context.

    Attributes:
        email (str):
        first_name (str):
        last_name (str):
        email_verified (bool):
        app (PortalMeApp):
        terms (TermsStatus):
    """

    email: str
    first_name: str
    last_name: str
    email_verified: bool
    app: PortalMeApp
    terms: TermsStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        first_name = self.first_name

        last_name = self.last_name

        email_verified = self.email_verified

        app = self.app.to_dict()

        terms = self.terms.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "email_verified": email_verified,
                "app": app,
                "terms": terms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.portal_me_app import PortalMeApp  # noqa: PLC0415
        from ..models.terms_status import TermsStatus  # noqa: PLC0415

        d = dict(src_dict)
        email = d.pop("email")

        first_name = d.pop("first_name")

        last_name = d.pop("last_name")

        email_verified = d.pop("email_verified")

        app = PortalMeApp.from_dict(d.pop("app"))

        terms = TermsStatus.from_dict(d.pop("terms"))

        portal_me = cls(
            email=email,
            first_name=first_name,
            last_name=last_name,
            email_verified=email_verified,
            app=app,
            terms=terms,
        )

        portal_me.additional_properties = d
        return portal_me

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
