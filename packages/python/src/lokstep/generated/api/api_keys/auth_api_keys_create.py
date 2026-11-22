from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.api_key_create_request_request import ApiKeyCreateRequestRequest
from ...models.api_key_created_response import ApiKeyCreatedResponse
from ...models.error_response import ErrorResponse
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: ApiKeyCreateRequestRequest
    | ApiKeyCreateRequestRequest
    | ApiKeyCreateRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/api-keys",
    }

    if isinstance(body, ApiKeyCreateRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, ApiKeyCreateRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, ApiKeyCreateRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApiKeyCreatedResponse | ErrorResponse | None:
    if response.status_code == 201:
        response_201 = ApiKeyCreatedResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ApiKeyCreatedResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ApiKeyCreateRequestRequest
    | ApiKeyCreateRequestRequest
    | ApiKeyCreateRequestRequest
    | Unset = UNSET,
) -> Response[ApiKeyCreatedResponse | ErrorResponse]:
    """Create an API key

    Args:
        body (ApiKeyCreateRequestRequest | Unset):
        body (ApiKeyCreateRequestRequest | Unset):
        body (ApiKeyCreateRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiKeyCreatedResponse | ErrorResponse]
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
    body: ApiKeyCreateRequestRequest
    | ApiKeyCreateRequestRequest
    | ApiKeyCreateRequestRequest
    | Unset = UNSET,
) -> ApiKeyCreatedResponse | ErrorResponse | None:
    """Create an API key

    Args:
        body (ApiKeyCreateRequestRequest | Unset):
        body (ApiKeyCreateRequestRequest | Unset):
        body (ApiKeyCreateRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiKeyCreatedResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ApiKeyCreateRequestRequest
    | ApiKeyCreateRequestRequest
    | ApiKeyCreateRequestRequest
    | Unset = UNSET,
) -> Response[ApiKeyCreatedResponse | ErrorResponse]:
    """Create an API key

    Args:
        body (ApiKeyCreateRequestRequest | Unset):
        body (ApiKeyCreateRequestRequest | Unset):
        body (ApiKeyCreateRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiKeyCreatedResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ApiKeyCreateRequestRequest
    | ApiKeyCreateRequestRequest
    | ApiKeyCreateRequestRequest
    | Unset = UNSET,
) -> ApiKeyCreatedResponse | ErrorResponse | None:
    """Create an API key

    Args:
        body (ApiKeyCreateRequestRequest | Unset):
        body (ApiKeyCreateRequestRequest | Unset):
        body (ApiKeyCreateRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiKeyCreatedResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
