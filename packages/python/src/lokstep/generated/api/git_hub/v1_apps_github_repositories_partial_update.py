from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.git_hub_repository import GitHubRepository
from ...models.patched_git_hub_repository_update_request import PatchedGitHubRepositoryUpdateRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    app_id: UUID,
    id: UUID,
    *,
    body: PatchedGitHubRepositoryUpdateRequest
    | PatchedGitHubRepositoryUpdateRequest
    | PatchedGitHubRepositoryUpdateRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/apps/{app_id}/github/repositories/{id}/".format(
            app_id=quote(str(app_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, PatchedGitHubRepositoryUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PatchedGitHubRepositoryUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, PatchedGitHubRepositoryUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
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
    body: PatchedGitHubRepositoryUpdateRequest
    | PatchedGitHubRepositoryUpdateRequest
    | PatchedGitHubRepositoryUpdateRequest
    | Unset = UNSET,
) -> Response[GitHubRepository]:
    """Update a linked GitHub repository

     Change catalog visibility or the primary flag, or replace the stored token.

    Args:
        app_id (UUID):
        id (UUID):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GitHubRepository]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        id=id,
        body=body,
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
    body: PatchedGitHubRepositoryUpdateRequest
    | PatchedGitHubRepositoryUpdateRequest
    | PatchedGitHubRepositoryUpdateRequest
    | Unset = UNSET,
) -> GitHubRepository | None:
    """Update a linked GitHub repository

     Change catalog visibility or the primary flag, or replace the stored token.

    Args:
        app_id (UUID):
        id (UUID):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):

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
        body=body,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedGitHubRepositoryUpdateRequest
    | PatchedGitHubRepositoryUpdateRequest
    | PatchedGitHubRepositoryUpdateRequest
    | Unset = UNSET,
) -> Response[GitHubRepository]:
    """Update a linked GitHub repository

     Change catalog visibility or the primary flag, or replace the stored token.

    Args:
        app_id (UUID):
        id (UUID):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GitHubRepository]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedGitHubRepositoryUpdateRequest
    | PatchedGitHubRepositoryUpdateRequest
    | PatchedGitHubRepositoryUpdateRequest
    | Unset = UNSET,
) -> GitHubRepository | None:
    """Update a linked GitHub repository

     Change catalog visibility or the primary flag, or replace the stored token.

    Args:
        app_id (UUID):
        id (UUID):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):
        body (PatchedGitHubRepositoryUpdateRequest | Unset):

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
            body=body,
        )
    ).parsed
