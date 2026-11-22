from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.build import Build
from ...models.build_request import BuildRequest
from typing import cast


def _get_kwargs(
    *,
    body: BuildRequest | BuildRequest | BuildRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/github/builds/",
    }

    if isinstance(body, BuildRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, BuildRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, BuildRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Build | None:
    if response.status_code == 201:
        response_201 = Build.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Build]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BuildRequest | BuildRequest | BuildRequest | Unset = UNSET,
) -> Response[Build]:
    """New release build (GitHub-dedicated)

     Register a new release build via lokdown user API key or JWT and send a Discord notification. The
    authenticated user must have owner or admin access to the build's app organization.

    Args:
        body (BuildRequest):
        body (BuildRequest):
        body (BuildRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Build]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BuildRequest | BuildRequest | BuildRequest | Unset = UNSET,
) -> Build | None:
    """New release build (GitHub-dedicated)

     Register a new release build via lokdown user API key or JWT and send a Discord notification. The
    authenticated user must have owner or admin access to the build's app organization.

    Args:
        body (BuildRequest):
        body (BuildRequest):
        body (BuildRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Build
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BuildRequest | BuildRequest | BuildRequest | Unset = UNSET,
) -> Response[Build]:
    """New release build (GitHub-dedicated)

     Register a new release build via lokdown user API key or JWT and send a Discord notification. The
    authenticated user must have owner or admin access to the build's app organization.

    Args:
        body (BuildRequest):
        body (BuildRequest):
        body (BuildRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Build]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BuildRequest | BuildRequest | BuildRequest | Unset = UNSET,
) -> Build | None:
    """New release build (GitHub-dedicated)

     Register a new release build via lokdown user API key or JWT and send a Discord notification. The
    authenticated user must have owner or admin access to the build's app organization.

    Args:
        body (BuildRequest):
        body (BuildRequest):
        body (BuildRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Build
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
