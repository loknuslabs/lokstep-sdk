from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.prepare_build_request_request import PrepareBuildRequestRequest
from ...models.prepare_build_response import PrepareBuildResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PrepareBuildRequestRequest
    | PrepareBuildRequestRequest
    | PrepareBuildRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/ci/builds/prepare/",
    }

    if isinstance(body, PrepareBuildRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | PrepareBuildResponse | None:
    if response.status_code == 201:
        response_201 = PrepareBuildResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | PrepareBuildResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PrepareBuildRequestRequest
    | PrepareBuildRequestRequest
    | PrepareBuildRequestRequest
    | Unset = UNSET,
) -> Response[Any | PrepareBuildResponse]:
    """Prepare a CI build: resolve its policy and sign its runtime manifest

    Args:
        body (PrepareBuildRequestRequest):
        body (PrepareBuildRequestRequest):
        body (PrepareBuildRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PrepareBuildResponse]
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
    body: PrepareBuildRequestRequest
    | PrepareBuildRequestRequest
    | PrepareBuildRequestRequest
    | Unset = UNSET,
) -> Any | PrepareBuildResponse | None:
    """Prepare a CI build: resolve its policy and sign its runtime manifest

    Args:
        body (PrepareBuildRequestRequest):
        body (PrepareBuildRequestRequest):
        body (PrepareBuildRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PrepareBuildResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PrepareBuildRequestRequest
    | PrepareBuildRequestRequest
    | PrepareBuildRequestRequest
    | Unset = UNSET,
) -> Response[Any | PrepareBuildResponse]:
    """Prepare a CI build: resolve its policy and sign its runtime manifest

    Args:
        body (PrepareBuildRequestRequest):
        body (PrepareBuildRequestRequest):
        body (PrepareBuildRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PrepareBuildResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PrepareBuildRequestRequest
    | PrepareBuildRequestRequest
    | PrepareBuildRequestRequest
    | Unset = UNSET,
) -> Any | PrepareBuildResponse | None:
    """Prepare a CI build: resolve its policy and sign its runtime manifest

    Args:
        body (PrepareBuildRequestRequest):
        body (PrepareBuildRequestRequest):
        body (PrepareBuildRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PrepareBuildResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
