from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.backup_code_verify_request_request import BackupCodeVerifyRequestRequest
from ...models.backup_code_verify_response import BackupCodeVerifyResponse
from ...models.error_response import ErrorResponse
from typing import cast


def _get_kwargs(
    *,
    body: BackupCodeVerifyRequestRequest
    | BackupCodeVerifyRequestRequest
    | BackupCodeVerifyRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/2fa/verify/backup",
    }

    if isinstance(body, BackupCodeVerifyRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, BackupCodeVerifyRequestRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, BackupCodeVerifyRequestRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | BackupCodeVerifyResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = BackupCodeVerifyResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | BackupCodeVerifyResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BackupCodeVerifyRequestRequest
    | BackupCodeVerifyRequestRequest
    | BackupCodeVerifyRequestRequest
    | Unset = UNSET,
) -> Response[Any | BackupCodeVerifyResponse | ErrorResponse]:
    """Verify backup code and complete login

    Args:
        body (BackupCodeVerifyRequestRequest):
        body (BackupCodeVerifyRequestRequest):
        body (BackupCodeVerifyRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BackupCodeVerifyResponse | ErrorResponse]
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
    body: BackupCodeVerifyRequestRequest
    | BackupCodeVerifyRequestRequest
    | BackupCodeVerifyRequestRequest
    | Unset = UNSET,
) -> Any | BackupCodeVerifyResponse | ErrorResponse | None:
    """Verify backup code and complete login

    Args:
        body (BackupCodeVerifyRequestRequest):
        body (BackupCodeVerifyRequestRequest):
        body (BackupCodeVerifyRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BackupCodeVerifyResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BackupCodeVerifyRequestRequest
    | BackupCodeVerifyRequestRequest
    | BackupCodeVerifyRequestRequest
    | Unset = UNSET,
) -> Response[Any | BackupCodeVerifyResponse | ErrorResponse]:
    """Verify backup code and complete login

    Args:
        body (BackupCodeVerifyRequestRequest):
        body (BackupCodeVerifyRequestRequest):
        body (BackupCodeVerifyRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BackupCodeVerifyResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: BackupCodeVerifyRequestRequest
    | BackupCodeVerifyRequestRequest
    | BackupCodeVerifyRequestRequest
    | Unset = UNSET,
) -> Any | BackupCodeVerifyResponse | ErrorResponse | None:
    """Verify backup code and complete login

    Args:
        body (BackupCodeVerifyRequestRequest):
        body (BackupCodeVerifyRequestRequest):
        body (BackupCodeVerifyRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BackupCodeVerifyResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
