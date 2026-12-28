from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_approval_status_request_request import DeviceApprovalStatusRequestRequest
from ...models.device_approval_status_response import DeviceApprovalStatusResponse
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DeviceApprovalStatusRequestRequest
    | DeviceApprovalStatusRequestRequest
    | DeviceApprovalStatusRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/device/status",
    }

    if isinstance(body, DeviceApprovalStatusRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceApprovalStatusResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = DeviceApprovalStatusResponse.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeviceApprovalStatusResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: DeviceApprovalStatusRequestRequest
    | DeviceApprovalStatusRequestRequest
    | DeviceApprovalStatusRequestRequest
    | Unset = UNSET,
) -> Response[DeviceApprovalStatusResponse | ErrorResponse]:
    """Check a new device's request

     Called by the new device every few seconds. When `claimed`, show `match_number`. Tokens are returned
    once, the first time the status is `approved`.

    Args:
        body (DeviceApprovalStatusRequestRequest):
        body (DeviceApprovalStatusRequestRequest):
        body (DeviceApprovalStatusRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceApprovalStatusResponse | ErrorResponse]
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
    body: DeviceApprovalStatusRequestRequest
    | DeviceApprovalStatusRequestRequest
    | DeviceApprovalStatusRequestRequest
    | Unset = UNSET,
) -> DeviceApprovalStatusResponse | ErrorResponse | None:
    """Check a new device's request

     Called by the new device every few seconds. When `claimed`, show `match_number`. Tokens are returned
    once, the first time the status is `approved`.

    Args:
        body (DeviceApprovalStatusRequestRequest):
        body (DeviceApprovalStatusRequestRequest):
        body (DeviceApprovalStatusRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceApprovalStatusResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: DeviceApprovalStatusRequestRequest
    | DeviceApprovalStatusRequestRequest
    | DeviceApprovalStatusRequestRequest
    | Unset = UNSET,
) -> Response[DeviceApprovalStatusResponse | ErrorResponse]:
    """Check a new device's request

     Called by the new device every few seconds. When `claimed`, show `match_number`. Tokens are returned
    once, the first time the status is `approved`.

    Args:
        body (DeviceApprovalStatusRequestRequest):
        body (DeviceApprovalStatusRequestRequest):
        body (DeviceApprovalStatusRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceApprovalStatusResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: DeviceApprovalStatusRequestRequest
    | DeviceApprovalStatusRequestRequest
    | DeviceApprovalStatusRequestRequest
    | Unset = UNSET,
) -> DeviceApprovalStatusResponse | ErrorResponse | None:
    """Check a new device's request

     Called by the new device every few seconds. When `claimed`, show `match_number`. Tokens are returned
    once, the first time the status is `approved`.

    Args:
        body (DeviceApprovalStatusRequestRequest):
        body (DeviceApprovalStatusRequestRequest):
        body (DeviceApprovalStatusRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceApprovalStatusResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
