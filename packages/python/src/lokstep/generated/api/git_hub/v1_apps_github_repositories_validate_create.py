from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.git_hub_repository import GitHubRepository
from typing import cast
from uuid import UUID


def _get_kwargs(
    app_id: UUID,
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/apps/{app_id}/github/repositories/{id}/validate/".format(
            app_id=quote(str(app_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GitHubRepository | None:
    if response.status_code == 200:
        response_200 = GitHubRepository.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GitHubRepository]:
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
) -> Response[GitHubRepository]:
    """Validate a linked repository's credential

     Calls GitHub to confirm the stored credential still works. See `last_sync_error` in the response.

    Args:
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GitHubRepository]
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
) -> GitHubRepository | None:
    """Validate a linked repository's credential

     Calls GitHub to confirm the stored credential still works. See `last_sync_error` in the response.

    Args:
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GitHubRepository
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
) -> Response[GitHubRepository]:
    """Validate a linked repository's credential

     Calls GitHub to confirm the stored credential still works. See `last_sync_error` in the response.

    Args:
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GitHubRepository]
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
) -> GitHubRepository | None:
    """Validate a linked repository's credential

     Calls GitHub to confirm the stored credential still works. See `last_sync_error` in the response.

    Args:
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GitHubRepository
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            id=id,
            client=client,
        )
    ).parsed
