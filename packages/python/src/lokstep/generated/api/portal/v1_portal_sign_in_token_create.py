from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.portal_token_request import PortalTokenRequest
from ...models.portal_token_response import PortalTokenResponse
from ...types import Response


def _get_kwargs(
    *,
    body: PortalTokenRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/portal-sign-in/token/",
    }

    _kwargs["data"] = body.to_dict()
    headers["Content-Type"] = "application/x-www-form-urlencoded"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | PortalTokenResponse | None:
    if response.status_code == 200:
        response_200 = PortalTokenResponse.from_dict(response.json())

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
) -> Response[Any | PortalTokenResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PortalTokenRequest,
) -> Response[Any | PortalTokenResponse]:
    """Exchange a code or refresh token

     Standard OAuth 2.0 token endpoint for the `authorization_code` (with PKCE) and `refresh_token`
    grants. The tokens it returns only work for one app.

    Args:
        body (PortalTokenRequest): Documentation only. The token endpoint reads the form itself.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PortalTokenResponse]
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
    body: PortalTokenRequest,
) -> Any | PortalTokenResponse | None:
    """Exchange a code or refresh token

     Standard OAuth 2.0 token endpoint for the `authorization_code` (with PKCE) and `refresh_token`
    grants. The tokens it returns only work for one app.

    Args:
        body (PortalTokenRequest): Documentation only. The token endpoint reads the form itself.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PortalTokenResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PortalTokenRequest,
) -> Response[Any | PortalTokenResponse]:
    """Exchange a code or refresh token

     Standard OAuth 2.0 token endpoint for the `authorization_code` (with PKCE) and `refresh_token`
    grants. The tokens it returns only work for one app.

    Args:
        body (PortalTokenRequest): Documentation only. The token endpoint reads the form itself.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PortalTokenResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PortalTokenRequest,
) -> Any | PortalTokenResponse | None:
    """Exchange a code or refresh token

     Standard OAuth 2.0 token endpoint for the `authorization_code` (with PKCE) and `refresh_token`
    grants. The tokens it returns only work for one app.

    Args:
        body (PortalTokenRequest): Documentation only. The token endpoint reads the form itself.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PortalTokenResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
