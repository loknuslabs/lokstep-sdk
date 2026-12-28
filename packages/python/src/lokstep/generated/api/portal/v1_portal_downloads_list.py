from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_portal_download_list import PaginatedPortalDownloadList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    latest: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["latest"] = latest

    params["page"] = page

    params["page_size"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/portal/downloads/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | PaginatedPortalDownloadList | None:
    if response.status_code == 200:
        response_200 = PaginatedPortalDownloadList.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | PaginatedPortalDownloadList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    latest: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[Any | PaginatedPortalDownloadList]:
    """List the app's builds you can download

     Newest first. Stable builds are open to everyone when the app is publicly listed, and otherwise to
    people with a license or a role on the app. Other tracks need an active license or a role that
    includes them.

    Args:
        latest (bool | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedPortalDownloadList]
    """

    kwargs = _get_kwargs(
        latest=latest,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    latest: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Any | PaginatedPortalDownloadList | None:
    """List the app's builds you can download

     Newest first. Stable builds are open to everyone when the app is publicly listed, and otherwise to
    people with a license or a role on the app. Other tracks need an active license or a role that
    includes them.

    Args:
        latest (bool | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedPortalDownloadList
    """

    return sync_detailed(
        client=client,
        latest=latest,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    latest: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[Any | PaginatedPortalDownloadList]:
    """List the app's builds you can download

     Newest first. Stable builds are open to everyone when the app is publicly listed, and otherwise to
    people with a license or a role on the app. Other tracks need an active license or a role that
    includes them.

    Args:
        latest (bool | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedPortalDownloadList]
    """

    kwargs = _get_kwargs(
        latest=latest,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    latest: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Any | PaginatedPortalDownloadList | None:
    """List the app's builds you can download

     Newest first. Stable builds are open to everyone when the app is publicly listed, and otherwise to
    people with a license or a role on the app. Other tracks need an active license or a role that
    includes them.

    Args:
        latest (bool | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedPortalDownloadList
    """

    return (
        await asyncio_detailed(
            client=client,
            latest=latest,
            page=page,
            page_size=page_size,
        )
    ).parsed
