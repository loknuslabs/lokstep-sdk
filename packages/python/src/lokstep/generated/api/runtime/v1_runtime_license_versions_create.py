from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.installer_versions_request_request import InstallerVersionsRequestRequest
from ...models.installer_versions_response import InstallerVersionsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: InstallerVersionsRequestRequest
    | InstallerVersionsRequestRequest
    | InstallerVersionsRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runtime/license/versions/",
    }

    if isinstance(body, InstallerVersionsRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | InstallerVersionsResponse | None:
    if response.status_code == 200:
        response_200 = InstallerVersionsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | InstallerVersionsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: InstallerVersionsRequestRequest
    | InstallerVersionsRequestRequest
    | InstallerVersionsRequestRequest
    | Unset = UNSET,
) -> Response[Any | InstallerVersionsResponse]:
    """Check a license key and list the versions it may use

     For install and update scripts, before the app runs. Uses none of the key's machines. Lists up to 50
    container versions of the server and of the client, newest first, on the channels the key opens, and
    the pairs that the publisher recorded as working together. A key that doesn't work, for whatever
    reason, or belongs to another app answers 400 `LICENSE_INVALID`. Counts toward the license check
    limit.

    Args:
        body (InstallerVersionsRequestRequest):
        body (InstallerVersionsRequestRequest):
        body (InstallerVersionsRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InstallerVersionsResponse]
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
    body: InstallerVersionsRequestRequest
    | InstallerVersionsRequestRequest
    | InstallerVersionsRequestRequest
    | Unset = UNSET,
) -> Any | InstallerVersionsResponse | None:
    """Check a license key and list the versions it may use

     For install and update scripts, before the app runs. Uses none of the key's machines. Lists up to 50
    container versions of the server and of the client, newest first, on the channels the key opens, and
    the pairs that the publisher recorded as working together. A key that doesn't work, for whatever
    reason, or belongs to another app answers 400 `LICENSE_INVALID`. Counts toward the license check
    limit.

    Args:
        body (InstallerVersionsRequestRequest):
        body (InstallerVersionsRequestRequest):
        body (InstallerVersionsRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InstallerVersionsResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: InstallerVersionsRequestRequest
    | InstallerVersionsRequestRequest
    | InstallerVersionsRequestRequest
    | Unset = UNSET,
) -> Response[Any | InstallerVersionsResponse]:
    """Check a license key and list the versions it may use

     For install and update scripts, before the app runs. Uses none of the key's machines. Lists up to 50
    container versions of the server and of the client, newest first, on the channels the key opens, and
    the pairs that the publisher recorded as working together. A key that doesn't work, for whatever
    reason, or belongs to another app answers 400 `LICENSE_INVALID`. Counts toward the license check
    limit.

    Args:
        body (InstallerVersionsRequestRequest):
        body (InstallerVersionsRequestRequest):
        body (InstallerVersionsRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InstallerVersionsResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: InstallerVersionsRequestRequest
    | InstallerVersionsRequestRequest
    | InstallerVersionsRequestRequest
    | Unset = UNSET,
) -> Any | InstallerVersionsResponse | None:
    """Check a license key and list the versions it may use

     For install and update scripts, before the app runs. Uses none of the key's machines. Lists up to 50
    container versions of the server and of the client, newest first, on the channels the key opens, and
    the pairs that the publisher recorded as working together. A key that doesn't work, for whatever
    reason, or belongs to another app answers 400 `LICENSE_INVALID`. Counts toward the license check
    limit.

    Args:
        body (InstallerVersionsRequestRequest):
        body (InstallerVersionsRequestRequest):
        body (InstallerVersionsRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InstallerVersionsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
