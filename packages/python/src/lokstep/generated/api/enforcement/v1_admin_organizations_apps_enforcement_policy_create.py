from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.policy_node_list_response import PolicyNodeListResponse
from ...types import Response


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/enforcement/policy/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PolicyNodeListResponse | None:
    if response.status_code == 200:
        response_200 = PolicyNodeListResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PolicyNodeListResponse]:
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
) -> Response[PolicyNodeListResponse]:
    """List or create policy nodes (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PolicyNodeListResponse]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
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
) -> PolicyNodeListResponse | None:
    """List or create policy nodes (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PolicyNodeListResponse
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PolicyNodeListResponse]:
    """List or create policy nodes (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PolicyNodeListResponse]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> PolicyNodeListResponse | None:
    """List or create policy nodes (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PolicyNodeListResponse
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
        )
    ).parsed
