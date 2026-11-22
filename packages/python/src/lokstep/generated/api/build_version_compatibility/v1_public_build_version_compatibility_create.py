from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.build_version_compatibility_request import BuildVersionCompatibilityRequest
from ...models.build_version_compatibility_response import BuildVersionCompatibilityResponse
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: BuildVersionCompatibilityRequest
    | BuildVersionCompatibilityRequest
    | BuildVersionCompatibilityRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/public/build-version-compatibility/",
    }

    if isinstance(body, BuildVersionCompatibilityRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, BuildVersionCompatibilityRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, BuildVersionCompatibilityRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BuildVersionCompatibilityResponse | None:
    if response.status_code == 200:
        response_200 = BuildVersionCompatibilityResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BuildVersionCompatibilityResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BuildVersionCompatibilityRequest
    | BuildVersionCompatibilityRequest
    | BuildVersionCompatibilityRequest
    | Unset = UNSET,
) -> Response[BuildVersionCompatibilityResponse]:
    """[PUBLIC] Get Build Version Compatibility System

     Retrieve compatibility data filtered by client platform and application. Provide a license_key
    (scoped to its app) or an explicit app id.

    Args:
        body (BuildVersionCompatibilityRequest | Unset):
        body (BuildVersionCompatibilityRequest | Unset):
        body (BuildVersionCompatibilityRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildVersionCompatibilityResponse]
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
    client: AuthenticatedClient,
    body: BuildVersionCompatibilityRequest
    | BuildVersionCompatibilityRequest
    | BuildVersionCompatibilityRequest
    | Unset = UNSET,
) -> BuildVersionCompatibilityResponse | None:
    """[PUBLIC] Get Build Version Compatibility System

     Retrieve compatibility data filtered by client platform and application. Provide a license_key
    (scoped to its app) or an explicit app id.

    Args:
        body (BuildVersionCompatibilityRequest | Unset):
        body (BuildVersionCompatibilityRequest | Unset):
        body (BuildVersionCompatibilityRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildVersionCompatibilityResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BuildVersionCompatibilityRequest
    | BuildVersionCompatibilityRequest
    | BuildVersionCompatibilityRequest
    | Unset = UNSET,
) -> Response[BuildVersionCompatibilityResponse]:
    """[PUBLIC] Get Build Version Compatibility System

     Retrieve compatibility data filtered by client platform and application. Provide a license_key
    (scoped to its app) or an explicit app id.

    Args:
        body (BuildVersionCompatibilityRequest | Unset):
        body (BuildVersionCompatibilityRequest | Unset):
        body (BuildVersionCompatibilityRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildVersionCompatibilityResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: BuildVersionCompatibilityRequest
    | BuildVersionCompatibilityRequest
    | BuildVersionCompatibilityRequest
    | Unset = UNSET,
) -> BuildVersionCompatibilityResponse | None:
    """[PUBLIC] Get Build Version Compatibility System

     Retrieve compatibility data filtered by client platform and application. Provide a license_key
    (scoped to its app) or an explicit app id.

    Args:
        body (BuildVersionCompatibilityRequest | Unset):
        body (BuildVersionCompatibilityRequest | Unset):
        body (BuildVersionCompatibilityRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildVersionCompatibilityResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
