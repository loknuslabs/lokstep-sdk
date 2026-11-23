from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paginated_support_ticket_list import PaginatedSupportTicketList
from ...models.paginated_support_ticket_list_list import PaginatedSupportTicketListList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/support-tickets/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedSupportTicketList | PaginatedSupportTicketListList | None:
    if response.status_code == 200:
        response_200 = PaginatedSupportTicketListList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = PaginatedSupportTicketList.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedSupportTicketList | PaginatedSupportTicketListList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> Response[PaginatedSupportTicketList | PaginatedSupportTicketListList]:
    """List or create support tickets

     AUTHENTICATED: List the support tickets you own or that belong to your organizations, or create a
    new one. Created tickets are always owned by the authenticated user.

    Args:
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedSupportTicketList | PaginatedSupportTicketListList]
    """

    kwargs = _get_kwargs(
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> PaginatedSupportTicketList | PaginatedSupportTicketListList | None:
    """List or create support tickets

     AUTHENTICATED: List the support tickets you own or that belong to your organizations, or create a
    new one. Created tickets are always owned by the authenticated user.

    Args:
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedSupportTicketList | PaginatedSupportTicketListList
    """

    return sync_detailed(
        client=client,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> Response[PaginatedSupportTicketList | PaginatedSupportTicketListList]:
    """List or create support tickets

     AUTHENTICATED: List the support tickets you own or that belong to your organizations, or create a
    new one. Created tickets are always owned by the authenticated user.

    Args:
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedSupportTicketList | PaginatedSupportTicketListList]
    """

    kwargs = _get_kwargs(
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> PaginatedSupportTicketList | PaginatedSupportTicketListList | None:
    """List or create support tickets

     AUTHENTICATED: List the support tickets you own or that belong to your organizations, or create a
    new one. Created tickets are always owned by the authenticated user.

    Args:
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedSupportTicketList | PaginatedSupportTicketListList
    """

    return (
        await asyncio_detailed(
            client=client,
            page=page,
        )
    ).parsed
