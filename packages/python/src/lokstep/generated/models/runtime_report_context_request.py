from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RuntimeReportContextRequest")


@_attrs_define
class RuntimeReportContextRequest:
    """What the report is about. Free text from the app, shown to reviewers as it is.

    Attributes:
        app_version (str | Unset):  Default: ''.
        server_version (str | Unset):  Default: ''.
        browser (str | Unset):  Default: ''.
        platform (str | Unset):  Default: ''.
    """

    app_version: str | Unset = ""
    server_version: str | Unset = ""
    browser: str | Unset = ""
    platform: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_version = self.app_version

        server_version = self.server_version

        browser = self.browser

        platform = self.platform

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_version is not UNSET:
            field_dict["app_version"] = app_version
        if server_version is not UNSET:
            field_dict["server_version"] = server_version
        if browser is not UNSET:
            field_dict["browser"] = browser
        if platform is not UNSET:
            field_dict["platform"] = platform

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_version = d.pop("app_version", UNSET)

        server_version = d.pop("server_version", UNSET)

        browser = d.pop("browser", UNSET)

        platform = d.pop("platform", UNSET)

        runtime_report_context_request = cls(
            app_version=app_version,
            server_version=server_version,
            browser=browser,
            platform=platform,
        )

        runtime_report_context_request.additional_properties = d
        return runtime_report_context_request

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
