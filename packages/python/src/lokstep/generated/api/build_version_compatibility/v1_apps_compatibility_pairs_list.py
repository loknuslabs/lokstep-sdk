from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_compatibility_pair_list import PaginatedCompatibilityPairList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: UUID,
    *,
    client_version: str | Unset = UNSET,
    page: int | Unset = UNSET,
    server_version: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["client_version"] = client_version

    params["page"] = page

    params["server_version"] = server_version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/apps/{app_id}/compatibility-pairs/".format(
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedCompatibilityPairList | None:
    if response.status_code == 200:
        response_200 = PaginatedCompatibilityPairList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedCompatibilityPairList]:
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
    client_version: str | Unset = UNSET,
    page: int | Unset = UNSET,
    server_version: str | Unset = UNSET,
) -> Response[PaginatedCompatibilityPairList]:
    """List or create compatibility pairs of an app

     Server and client versions of the app that work together. Owners, admins and developers see and
    create all of them. Everyone else with a role on the app sees the pairs of builds that they can see.

    Args:
        app_id (UUID):
        client_version (str | Unset):
        page (int | Unset):
        server_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedCompatibilityPairList]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        client_version=client_version,
        page=page,
        server_version=server_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    client_version: str | Unset = UNSET,
    page: int | Unset = UNSET,
    server_version: str | Unset = UNSET,
) -> PaginatedCompatibilityPairList | None:
    """List or create compatibility pairs of an app

     Server and client versions of the app that work together. Owners, admins and developers see and
    create all of them. Everyone else with a role on the app sees the pairs of builds that they can see.

    Args:
        app_id (UUID):
        client_version (str | Unset):
        page (int | Unset):
        server_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedCompatibilityPairList
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
        client_version=client_version,
        page=page,
        server_version=server_version,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    client_version: str | Unset = UNSET,
    page: int | Unset = UNSET,
    server_version: str | Unset = UNSET,
) -> Response[PaginatedCompatibilityPairList]:
    """List or create compatibility pairs of an app

     Server and client versions of the app that work together. Owners, admins and developers see and
    create all of them. Everyone else with a role on the app sees the pairs of builds that they can see.

    Args:
        app_id (UUID):
        client_version (str | Unset):
        page (int | Unset):
        server_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedCompatibilityPairList]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        client_version=client_version,
        page=page,
        server_version=server_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    client_version: str | Unset = UNSET,
    page: int | Unset = UNSET,
    server_version: str | Unset = UNSET,
) -> PaginatedCompatibilityPairList | None:
    """List or create compatibility pairs of an app

     Server and client versions of the app that work together. Owners, admins and developers see and
    create all of them. Everyone else with a role on the app sees the pairs of builds that they can see.

    Args:
        app_id (UUID):
        client_version (str | Unset):
        page (int | Unset):
        server_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedCompatibilityPairList
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            client_version=client_version,
            page=page,
            server_version=server_version,
        )
    ).parsed
