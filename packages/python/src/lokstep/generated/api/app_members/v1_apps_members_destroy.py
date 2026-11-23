from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.app_member import AppMember
from ...types import Response


def _get_kwargs(
    app_id: UUID,
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/apps/{app_id}/members/{id}/".format(
            app_id=quote(str(app_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AppMember | None:
    if response.status_code == 200:
        response_200 = AppMember.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AppMember]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AppMember]:
    """Retrieve, change or remove an application member

     Change a member's role or status (suspend and reinstate are status changes), or remove the member.
    You cannot change your own row, grant a role above your own, or modify a member whose effective role
    is at or above yours unless you are an organization owner, organization admin or staff.

    Args:
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppMember]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> AppMember | None:
    """Retrieve, change or remove an application member

     Change a member's role or status (suspend and reinstate are status changes), or remove the member.
    You cannot change your own row, grant a role above your own, or modify a member whose effective role
    is at or above yours unless you are an organization owner, organization admin or staff.

    Args:
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppMember
    """

    return sync_detailed(
        app_id=app_id,
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AppMember]:
    """Retrieve, change or remove an application member

     Change a member's role or status (suspend and reinstate are status changes), or remove the member.
    You cannot change your own row, grant a role above your own, or modify a member whose effective role
    is at or above yours unless you are an organization owner, organization admin or staff.

    Args:
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppMember]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> AppMember | None:
    """Retrieve, change or remove an application member

     Change a member's role or status (suspend and reinstate are status changes), or remove the member.
    You cannot change your own row, grant a role above your own, or modify a member whose effective role
    is at or above yours unless you are an organization owner, organization admin or staff.

    Args:
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppMember
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            id=id,
            client=client,
        )
    ).parsed
