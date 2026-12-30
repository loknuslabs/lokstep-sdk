from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_public_app_list import PaginatedPublicAppList
from ...models.v1_public_apps_list_category import (
    V1PublicAppsListCategory,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    category: V1PublicAppsListCategory | Unset = UNSET,
    page: int | Unset = UNSET,
    search: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_category: str | Unset = UNSET
    if not isinstance(category, Unset):
        json_category = category

    params["category"] = json_category

    params["page"] = page

    params["search"] = search

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/public/apps/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedPublicAppList | None:
    if response.status_code == 200:
        response_200 = PaginatedPublicAppList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedPublicAppList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    category: V1PublicAppsListCategory | Unset = UNSET,
    page: int | Unset = UNSET,
    search: str | Unset = UNSET,
) -> Response[PaginatedPublicAppList]:
    """List public apps

     Public catalog of apps an organization has chosen to list. An app is included only when it is
    public, active, and its organization is active. `description` holds the first 500 characters.

    Args:
        category (V1PublicAppsListCategory | Unset):
        page (int | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedPublicAppList]
    """

    kwargs = _get_kwargs(
        category=category,
        page=page,
        search=search,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    category: V1PublicAppsListCategory | Unset = UNSET,
    page: int | Unset = UNSET,
    search: str | Unset = UNSET,
) -> PaginatedPublicAppList | None:
    """List public apps

     Public catalog of apps an organization has chosen to list. An app is included only when it is
    public, active, and its organization is active. `description` holds the first 500 characters.

    Args:
        category (V1PublicAppsListCategory | Unset):
        page (int | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedPublicAppList
    """

    return sync_detailed(
        client=client,
        category=category,
        page=page,
        search=search,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    category: V1PublicAppsListCategory | Unset = UNSET,
    page: int | Unset = UNSET,
    search: str | Unset = UNSET,
) -> Response[PaginatedPublicAppList]:
    """List public apps

     Public catalog of apps an organization has chosen to list. An app is included only when it is
    public, active, and its organization is active. `description` holds the first 500 characters.

    Args:
        category (V1PublicAppsListCategory | Unset):
        page (int | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedPublicAppList]
    """

    kwargs = _get_kwargs(
        category=category,
        page=page,
        search=search,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    category: V1PublicAppsListCategory | Unset = UNSET,
    page: int | Unset = UNSET,
    search: str | Unset = UNSET,
) -> PaginatedPublicAppList | None:
    """List public apps

     Public catalog of apps an organization has chosen to list. An app is included only when it is
    public, active, and its organization is active. `description` holds the first 500 characters.

    Args:
        category (V1PublicAppsListCategory | Unset):
        page (int | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedPublicAppList
    """

    return (
        await asyncio_detailed(
            client=client,
            category=category,
            page=page,
            search=search,
        )
    ).parsed
