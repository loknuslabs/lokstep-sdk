from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_git_hub_issue_request import CreateGitHubIssueRequest
from ...models.git_hub_issue_link import GitHubIssueLink
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    body: CreateGitHubIssueRequest
    | CreateGitHubIssueRequest
    | CreateGitHubIssueRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/beta-feedback/{id}/github-issue/".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, CreateGitHubIssueRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreateGitHubIssueRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, CreateGitHubIssueRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | GitHubIssueLink | None:
    if response.status_code == 201:
        response_201 = GitHubIssueLink.from_dict(response.json())

        return response_201

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 424:
        response_424 = cast(Any, None)
        return response_424

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | GitHubIssueLink]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateGitHubIssueRequest
    | CreateGitHubIssueRequest
    | CreateGitHubIssueRequest
    | Unset = UNSET,
) -> Response[Any | GitHubIssueLink]:
    """Create a GitHub issue from a beta feedback report

     Creates an issue in the application's default (or given) repository with the ticket's details.
    Returns 409 if the ticket already has an issue in that repository.

    Args:
        id (UUID):
        body (CreateGitHubIssueRequest | Unset):
        body (CreateGitHubIssueRequest | Unset):
        body (CreateGitHubIssueRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GitHubIssueLink]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateGitHubIssueRequest
    | CreateGitHubIssueRequest
    | CreateGitHubIssueRequest
    | Unset = UNSET,
) -> Any | GitHubIssueLink | None:
    """Create a GitHub issue from a beta feedback report

     Creates an issue in the application's default (or given) repository with the ticket's details.
    Returns 409 if the ticket already has an issue in that repository.

    Args:
        id (UUID):
        body (CreateGitHubIssueRequest | Unset):
        body (CreateGitHubIssueRequest | Unset):
        body (CreateGitHubIssueRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GitHubIssueLink
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateGitHubIssueRequest
    | CreateGitHubIssueRequest
    | CreateGitHubIssueRequest
    | Unset = UNSET,
) -> Response[Any | GitHubIssueLink]:
    """Create a GitHub issue from a beta feedback report

     Creates an issue in the application's default (or given) repository with the ticket's details.
    Returns 409 if the ticket already has an issue in that repository.

    Args:
        id (UUID):
        body (CreateGitHubIssueRequest | Unset):
        body (CreateGitHubIssueRequest | Unset):
        body (CreateGitHubIssueRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GitHubIssueLink]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateGitHubIssueRequest
    | CreateGitHubIssueRequest
    | CreateGitHubIssueRequest
    | Unset = UNSET,
) -> Any | GitHubIssueLink | None:
    """Create a GitHub issue from a beta feedback report

     Creates an issue in the application's default (or given) repository with the ticket's details.
    Returns 409 if the ticket already has an issue in that repository.

    Args:
        id (UUID):
        body (CreateGitHubIssueRequest | Unset):
        body (CreateGitHubIssueRequest | Unset):
        body (CreateGitHubIssueRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GitHubIssueLink
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
