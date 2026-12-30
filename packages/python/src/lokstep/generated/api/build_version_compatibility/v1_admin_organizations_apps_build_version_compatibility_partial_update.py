from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.build_version_compatibility import BuildVersionCompatibility
from ...models.patched_build_version_compatibility_request import (
    PatchedBuildVersionCompatibilityRequest,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    *,
    body: PatchedBuildVersionCompatibilityRequest
    | PatchedBuildVersionCompatibilityRequest
    | PatchedBuildVersionCompatibilityRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/build-version-compatibility/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
    }

    if isinstance(body, PatchedBuildVersionCompatibilityRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BuildVersionCompatibility | None:
    if response.status_code == 200:
        response_200 = BuildVersionCompatibility.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BuildVersionCompatibility]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBuildVersionCompatibilityRequest
    | PatchedBuildVersionCompatibilityRequest
    | PatchedBuildVersionCompatibilityRequest
    | Unset = UNSET,
) -> Response[BuildVersionCompatibility]:
    """[ADMIN] Update Build Version Compatibility Record

     Find a BuildVersionCompatibility record of the selected application by both versions. To change its
    versions, use `/api/v1/apps/{app_id}/compatibility-pairs/{id}/`.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedBuildVersionCompatibilityRequest | Unset):
        body (PatchedBuildVersionCompatibilityRequest | Unset):
        body (PatchedBuildVersionCompatibilityRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildVersionCompatibility]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBuildVersionCompatibilityRequest
    | PatchedBuildVersionCompatibilityRequest
    | PatchedBuildVersionCompatibilityRequest
    | Unset = UNSET,
) -> BuildVersionCompatibility | None:
    """[ADMIN] Update Build Version Compatibility Record

     Find a BuildVersionCompatibility record of the selected application by both versions. To change its
    versions, use `/api/v1/apps/{app_id}/compatibility-pairs/{id}/`.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedBuildVersionCompatibilityRequest | Unset):
        body (PatchedBuildVersionCompatibilityRequest | Unset):
        body (PatchedBuildVersionCompatibilityRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildVersionCompatibility
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBuildVersionCompatibilityRequest
    | PatchedBuildVersionCompatibilityRequest
    | PatchedBuildVersionCompatibilityRequest
    | Unset = UNSET,
) -> Response[BuildVersionCompatibility]:
    """[ADMIN] Update Build Version Compatibility Record

     Find a BuildVersionCompatibility record of the selected application by both versions. To change its
    versions, use `/api/v1/apps/{app_id}/compatibility-pairs/{id}/`.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedBuildVersionCompatibilityRequest | Unset):
        body (PatchedBuildVersionCompatibilityRequest | Unset):
        body (PatchedBuildVersionCompatibilityRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildVersionCompatibility]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBuildVersionCompatibilityRequest
    | PatchedBuildVersionCompatibilityRequest
    | PatchedBuildVersionCompatibilityRequest
    | Unset = UNSET,
) -> BuildVersionCompatibility | None:
    """[ADMIN] Update Build Version Compatibility Record

     Find a BuildVersionCompatibility record of the selected application by both versions. To change its
    versions, use `/api/v1/apps/{app_id}/compatibility-pairs/{id}/`.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedBuildVersionCompatibilityRequest | Unset):
        body (PatchedBuildVersionCompatibilityRequest | Unset):
        body (PatchedBuildVersionCompatibilityRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildVersionCompatibility
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
