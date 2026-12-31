from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.installer_pair import InstallerPair
    from ..models.installer_version import InstallerVersion


T = TypeVar("T", bound="InstallerVersionsResponse")


@_attrs_define
class InstallerVersionsResponse:
    """
    Attributes:
        channels (list[str]):
        server (list[InstallerVersion]):
        client (list[InstallerVersion]):
        pairs (list[InstallerPair]):
    """

    channels: list[str]
    server: list[InstallerVersion]
    client: list[InstallerVersion]
    pairs: list[InstallerPair]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channels = self.channels

        server = []
        for server_item_data in self.server:
            server_item = server_item_data.to_dict()
            server.append(server_item)

        client = []
        for client_item_data in self.client:
            client_item = client_item_data.to_dict()
            client.append(client_item)

        pairs = []
        for pairs_item_data in self.pairs:
            pairs_item = pairs_item_data.to_dict()
            pairs.append(pairs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channels": channels,
                "server": server,
                "client": client,
                "pairs": pairs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.installer_pair import InstallerPair  # noqa: PLC0415
        from ..models.installer_version import InstallerVersion  # noqa: PLC0415

        d = dict(src_dict)
        channels = cast(list[str], d.pop("channels"))

        server = []
        _server = d.pop("server")
        for server_item_data in _server:
            server_item = InstallerVersion.from_dict(server_item_data)

            server.append(server_item)

        client = []
        _client = d.pop("client")
        for client_item_data in _client:
            client_item = InstallerVersion.from_dict(client_item_data)

            client.append(client_item)

        pairs = []
        _pairs = d.pop("pairs")
        for pairs_item_data in _pairs:
            pairs_item = InstallerPair.from_dict(pairs_item_data)

            pairs.append(pairs_item)

        installer_versions_response = cls(
            channels=channels,
            server=server,
            client=client,
            pairs=pairs,
        )

        installer_versions_response.additional_properties = d
        return installer_versions_response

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
