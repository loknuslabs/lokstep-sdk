from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.build_version_compatibility_response import BuildVersionCompatibilityResponse
from ...models.v1_builds_version_upgrade_check_create_body import (
    V1BuildsVersionUpgradeCheckCreateBody,
)
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: V1BuildsVersionUpgradeCheckCreateBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/builds/version-upgrade-check/",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BuildVersionCompatibilityResponse | None:
    if response.status_code == 200:
        response_200 = BuildVersionCompatibilityResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BuildVersionCompatibilityResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: V1BuildsVersionUpgradeCheckCreateBody | Unset = UNSET,
) -> Response[BuildVersionCompatibilityResponse]:
    """Version Upgrade Check

     Check for available upgrades based on server and client checksums. Returns compatibility matrix
    filtered by inferred platforms, application, and license access level.

    Args:
        body (V1BuildsVersionUpgradeCheckCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildVersionCompatibilityResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: V1BuildsVersionUpgradeCheckCreateBody | Unset = UNSET,
) -> BuildVersionCompatibilityResponse | None:
    """Version Upgrade Check

     Check for available upgrades based on server and client checksums. Returns compatibility matrix
    filtered by inferred platforms, application, and license access level.

    Args:
        body (V1BuildsVersionUpgradeCheckCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildVersionCompatibilityResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: V1BuildsVersionUpgradeCheckCreateBody | Unset = UNSET,
) -> Response[BuildVersionCompatibilityResponse]:
    """Version Upgrade Check

     Check for available upgrades based on server and client checksums. Returns compatibility matrix
    filtered by inferred platforms, application, and license access level.

    Args:
        body (V1BuildsVersionUpgradeCheckCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildVersionCompatibilityResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: V1BuildsVersionUpgradeCheckCreateBody | Unset = UNSET,
) -> BuildVersionCompatibilityResponse | None:
    """Version Upgrade Check

     Check for available upgrades based on server and client checksums. Returns compatibility matrix
    filtered by inferred platforms, application, and license access level.

    Args:
        body (V1BuildsVersionUpgradeCheckCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildVersionCompatibilityResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
