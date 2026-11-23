from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.public_build_download import PublicBuildDownload
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    app: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["app"] = app

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/public/builds/{id}/".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PublicBuildDownload | None:
    if response.status_code == 200:
        response_200 = PublicBuildDownload.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PublicBuildDownload]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    app: str,
) -> Response[PublicBuildDownload]:
    """Retrieve a public build

     A stable build of a publicly listed application, addressed by build id and `app`.

    Args:
        id (UUID):
        app (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PublicBuildDownload]
    """

    kwargs = _get_kwargs(
        id=id,
        app=app,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    app: str,
) -> PublicBuildDownload | None:
    """Retrieve a public build

     A stable build of a publicly listed application, addressed by build id and `app`.

    Args:
        id (UUID):
        app (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PublicBuildDownload
    """

    return sync_detailed(
        id=id,
        client=client,
        app=app,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    app: str,
) -> Response[PublicBuildDownload]:
    """Retrieve a public build

     A stable build of a publicly listed application, addressed by build id and `app`.

    Args:
        id (UUID):
        app (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PublicBuildDownload]
    """

    kwargs = _get_kwargs(
        id=id,
        app=app,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    app: str,
) -> PublicBuildDownload | None:
    """Retrieve a public build

     A stable build of a publicly listed application, addressed by build id and `app`.

    Args:
        id (UUID):
        app (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PublicBuildDownload
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            app=app,
        )
    ).parsed
