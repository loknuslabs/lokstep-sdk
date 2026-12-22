from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.runtime_version_check_request_request import RuntimeVersionCheckRequestRequest
from ...models.runtime_version_check_response import RuntimeVersionCheckResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runtime/versions/check/",
    }

    if isinstance(body, RuntimeVersionCheckRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | RuntimeVersionCheckResponse | None:
    if response.status_code == 200:
        response_200 = RuntimeVersionCheckResponse.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | RuntimeVersionCheckResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | Unset = UNSET,
) -> Response[Any | RuntimeVersionCheckResponse]:
    """Check whether a newer build is available

     Called anonymously by `lokstep-runtime` at startup when the signed manifest enables update checks,
    and by web, desktop and mobile apps. Browsers may call it from any origin, without credentials.
    "Newer" means a more recently released, registered, non-revoked, CI-signed build of the same app,
    track, component, distribution, platform and architecture. An unknown, unregistered, unsigned or
    revoked `build_id` answers 404 `BUILD_IDENTITY_INVALID` (no detail on which).

    Args:
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RuntimeVersionCheckResponse]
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
    body: RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | Unset = UNSET,
) -> Any | RuntimeVersionCheckResponse | None:
    """Check whether a newer build is available

     Called anonymously by `lokstep-runtime` at startup when the signed manifest enables update checks,
    and by web, desktop and mobile apps. Browsers may call it from any origin, without credentials.
    "Newer" means a more recently released, registered, non-revoked, CI-signed build of the same app,
    track, component, distribution, platform and architecture. An unknown, unregistered, unsigned or
    revoked `build_id` answers 404 `BUILD_IDENTITY_INVALID` (no detail on which).

    Args:
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RuntimeVersionCheckResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | Unset = UNSET,
) -> Response[Any | RuntimeVersionCheckResponse]:
    """Check whether a newer build is available

     Called anonymously by `lokstep-runtime` at startup when the signed manifest enables update checks,
    and by web, desktop and mobile apps. Browsers may call it from any origin, without credentials.
    "Newer" means a more recently released, registered, non-revoked, CI-signed build of the same app,
    track, component, distribution, platform and architecture. An unknown, unregistered, unsigned or
    revoked `build_id` answers 404 `BUILD_IDENTITY_INVALID` (no detail on which).

    Args:
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RuntimeVersionCheckResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | Unset = UNSET,
) -> Any | RuntimeVersionCheckResponse | None:
    """Check whether a newer build is available

     Called anonymously by `lokstep-runtime` at startup when the signed manifest enables update checks,
    and by web, desktop and mobile apps. Browsers may call it from any origin, without credentials.
    "Newer" means a more recently released, registered, non-revoked, CI-signed build of the same app,
    track, component, distribution, platform and architecture. An unknown, unregistered, unsigned or
    revoked `build_id` answers 404 `BUILD_IDENTITY_INVALID` (no detail on which).

    Args:
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RuntimeVersionCheckResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
