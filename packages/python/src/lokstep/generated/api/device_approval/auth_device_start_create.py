from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_approval_start_request_request import DeviceApprovalStartRequestRequest
from ...models.device_approval_start_response import DeviceApprovalStartResponse
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DeviceApprovalStartRequestRequest
    | DeviceApprovalStartRequestRequest
    | DeviceApprovalStartRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/device/start",
    }

    if isinstance(body, DeviceApprovalStartRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceApprovalStartResponse | ErrorResponse | None:
    if response.status_code == 201:
        response_201 = DeviceApprovalStartResponse.from_dict(response.json())

        return response_201

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeviceApprovalStartResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: DeviceApprovalStartRequestRequest
    | DeviceApprovalStartRequestRequest
    | DeviceApprovalStartRequestRequest
    | Unset = UNSET,
) -> Response[DeviceApprovalStartResponse | ErrorResponse]:
    """Start signing in a new device

     Called by the new device. Show `code` and `qr_code`, then check `auth/device/status`.

    Args:
        body (DeviceApprovalStartRequestRequest | Unset):
        body (DeviceApprovalStartRequestRequest | Unset):
        body (DeviceApprovalStartRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceApprovalStartResponse | ErrorResponse]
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
    body: DeviceApprovalStartRequestRequest
    | DeviceApprovalStartRequestRequest
    | DeviceApprovalStartRequestRequest
    | Unset = UNSET,
) -> DeviceApprovalStartResponse | ErrorResponse | None:
    """Start signing in a new device

     Called by the new device. Show `code` and `qr_code`, then check `auth/device/status`.

    Args:
        body (DeviceApprovalStartRequestRequest | Unset):
        body (DeviceApprovalStartRequestRequest | Unset):
        body (DeviceApprovalStartRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceApprovalStartResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: DeviceApprovalStartRequestRequest
    | DeviceApprovalStartRequestRequest
    | DeviceApprovalStartRequestRequest
    | Unset = UNSET,
) -> Response[DeviceApprovalStartResponse | ErrorResponse]:
    """Start signing in a new device

     Called by the new device. Show `code` and `qr_code`, then check `auth/device/status`.

    Args:
        body (DeviceApprovalStartRequestRequest | Unset):
        body (DeviceApprovalStartRequestRequest | Unset):
        body (DeviceApprovalStartRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceApprovalStartResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: DeviceApprovalStartRequestRequest
    | DeviceApprovalStartRequestRequest
    | DeviceApprovalStartRequestRequest
    | Unset = UNSET,
) -> DeviceApprovalStartResponse | ErrorResponse | None:
    """Start signing in a new device

     Called by the new device. Show `code` and `qr_code`, then check `auth/device/status`.

    Args:
        body (DeviceApprovalStartRequestRequest | Unset):
        body (DeviceApprovalStartRequestRequest | Unset):
        body (DeviceApprovalStartRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceApprovalStartResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
