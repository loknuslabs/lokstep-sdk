from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paginated_public_build_download_list import PaginatedPublicBuildDownloadList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    app: str,
    component: str | Unset = UNSET,
    latest: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    platform: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["app"] = app

    params["component"] = component

    params["latest"] = latest

    params["page"] = page

    params["page_size"] = page_size

    params["platform"] = platform

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/public/builds/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedPublicBuildDownloadList | None:
    if response.status_code == 200:
        response_200 = PaginatedPublicBuildDownloadList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedPublicBuildDownloadList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    app: str,
    component: str | Unset = UNSET,
    latest: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    platform: str | Unset = UNSET,
) -> Response[PaginatedPublicBuildDownloadList]:
    """List public release history

     Stable builds of a publicly listed application, newest first, with release notes and download links.
    Use `latest=true` to keep only the newest build for each component and platform.

    Args:
        app (str):
        component (str | Unset):
        latest (bool | Unset):
        page (int | Unset):
        page_size (int | Unset):
        platform (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedPublicBuildDownloadList]
    """

    kwargs = _get_kwargs(
        app=app,
        component=component,
        latest=latest,
        page=page,
        page_size=page_size,
        platform=platform,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    app: str,
    component: str | Unset = UNSET,
    latest: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    platform: str | Unset = UNSET,
) -> PaginatedPublicBuildDownloadList | None:
    """List public release history

     Stable builds of a publicly listed application, newest first, with release notes and download links.
    Use `latest=true` to keep only the newest build for each component and platform.

    Args:
        app (str):
        component (str | Unset):
        latest (bool | Unset):
        page (int | Unset):
        page_size (int | Unset):
        platform (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedPublicBuildDownloadList
    """

    return sync_detailed(
        client=client,
        app=app,
        component=component,
        latest=latest,
        page=page,
        page_size=page_size,
        platform=platform,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    app: str,
    component: str | Unset = UNSET,
    latest: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    platform: str | Unset = UNSET,
) -> Response[PaginatedPublicBuildDownloadList]:
    """List public release history

     Stable builds of a publicly listed application, newest first, with release notes and download links.
    Use `latest=true` to keep only the newest build for each component and platform.

    Args:
        app (str):
        component (str | Unset):
        latest (bool | Unset):
        page (int | Unset):
        page_size (int | Unset):
        platform (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedPublicBuildDownloadList]
    """

    kwargs = _get_kwargs(
        app=app,
        component=component,
        latest=latest,
        page=page,
        page_size=page_size,
        platform=platform,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    app: str,
    component: str | Unset = UNSET,
    latest: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    platform: str | Unset = UNSET,
) -> PaginatedPublicBuildDownloadList | None:
    """List public release history

     Stable builds of a publicly listed application, newest first, with release notes and download links.
    Use `latest=true` to keep only the newest build for each component and platform.

    Args:
        app (str):
        component (str | Unset):
        latest (bool | Unset):
        page (int | Unset):
        page_size (int | Unset):
        platform (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedPublicBuildDownloadList
    """

    return (
        await asyncio_detailed(
            client=client,
            app=app,
            component=component,
            latest=latest,
            page=page,
            page_size=page_size,
            platform=platform,
        )
    ).parsed
