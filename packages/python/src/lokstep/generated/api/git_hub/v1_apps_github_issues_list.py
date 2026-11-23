from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paginated_git_hub_issue_link_list import PaginatedGitHubIssueLinkList
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    app_id: UUID,
    *,
    page: int | Unset = UNSET,
    repository: str | Unset = UNSET,
    state: str | Unset = UNSET,
    ticket_id: str | Unset = UNSET,
    ticket_type: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page"] = page

    params["repository"] = repository

    params["state"] = state

    params["ticket_id"] = ticket_id

    params["ticket_type"] = ticket_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/apps/{app_id}/github/issues/".format(
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedGitHubIssueLinkList | None:
    if response.status_code == 200:
        response_200 = PaginatedGitHubIssueLinkList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedGitHubIssueLinkList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    repository: str | Unset = UNSET,
    state: str | Unset = UNSET,
    ticket_id: str | Unset = UNSET,
    ticket_type: str | Unset = UNSET,
) -> Response[PaginatedGitHubIssueLinkList]:
    """List GitHub issues created from tickets

     Shared access rules: app managers only, and the organization needs the feedback module.

    Args:
        app_id (UUID):
        page (int | Unset):
        repository (str | Unset):
        state (str | Unset):
        ticket_id (str | Unset):
        ticket_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedGitHubIssueLinkList]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        page=page,
        repository=repository,
        state=state,
        ticket_id=ticket_id,
        ticket_type=ticket_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    repository: str | Unset = UNSET,
    state: str | Unset = UNSET,
    ticket_id: str | Unset = UNSET,
    ticket_type: str | Unset = UNSET,
) -> PaginatedGitHubIssueLinkList | None:
    """List GitHub issues created from tickets

     Shared access rules: app managers only, and the organization needs the feedback module.

    Args:
        app_id (UUID):
        page (int | Unset):
        repository (str | Unset):
        state (str | Unset):
        ticket_id (str | Unset):
        ticket_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedGitHubIssueLinkList
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
        page=page,
        repository=repository,
        state=state,
        ticket_id=ticket_id,
        ticket_type=ticket_type,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    repository: str | Unset = UNSET,
    state: str | Unset = UNSET,
    ticket_id: str | Unset = UNSET,
    ticket_type: str | Unset = UNSET,
) -> Response[PaginatedGitHubIssueLinkList]:
    """List GitHub issues created from tickets

     Shared access rules: app managers only, and the organization needs the feedback module.

    Args:
        app_id (UUID):
        page (int | Unset):
        repository (str | Unset):
        state (str | Unset):
        ticket_id (str | Unset):
        ticket_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedGitHubIssueLinkList]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        page=page,
        repository=repository,
        state=state,
        ticket_id=ticket_id,
        ticket_type=ticket_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    repository: str | Unset = UNSET,
    state: str | Unset = UNSET,
    ticket_id: str | Unset = UNSET,
    ticket_type: str | Unset = UNSET,
) -> PaginatedGitHubIssueLinkList | None:
    """List GitHub issues created from tickets

     Shared access rules: app managers only, and the organization needs the feedback module.

    Args:
        app_id (UUID):
        page (int | Unset):
        repository (str | Unset):
        state (str | Unset):
        ticket_id (str | Unset):
        ticket_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedGitHubIssueLinkList
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            page=page,
            repository=repository,
            state=state,
            ticket_id=ticket_id,
            ticket_type=ticket_type,
        )
    ).parsed
