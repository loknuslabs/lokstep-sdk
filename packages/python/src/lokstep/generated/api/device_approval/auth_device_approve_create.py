from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_approval_approve_request_request import DeviceApprovalApproveRequestRequest
from ...models.error_code_response import ErrorCodeResponse
from ...models.error_response import ErrorResponse
from ...models.message_response import MessageResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    request_id: UUID,
    *,
    body: DeviceApprovalApproveRequestRequest
    | DeviceApprovalApproveRequestRequest
    | DeviceApprovalApproveRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/device/{request_id}/approve".format(
            request_id=quote(str(request_id), safe=""),
        ),
    }

    if isinstance(body, DeviceApprovalApproveRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorCodeResponse | ErrorResponse | MessageResponse | None:
    if response.status_code == 200:
        response_200 = MessageResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorCodeResponse.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = ErrorCodeResponse.from_dict(response.json())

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
) -> Response[ErrorCodeResponse | ErrorResponse | MessageResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: DeviceApprovalApproveRequestRequest
    | DeviceApprovalApproveRequestRequest
    | DeviceApprovalApproveRequestRequest
    | Unset = UNSET,
) -> Response[ErrorCodeResponse | ErrorResponse | MessageResponse]:
    """Approve a new device

     Send the number shown on the new device. One wrong number ends the request.

    Args:
        request_id (UUID):
        body (DeviceApprovalApproveRequestRequest):
        body (DeviceApprovalApproveRequestRequest):
        body (DeviceApprovalApproveRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorCodeResponse | ErrorResponse | MessageResponse]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: DeviceApprovalApproveRequestRequest
    | DeviceApprovalApproveRequestRequest
    | DeviceApprovalApproveRequestRequest
    | Unset = UNSET,
) -> ErrorCodeResponse | ErrorResponse | MessageResponse | None:
    """Approve a new device

     Send the number shown on the new device. One wrong number ends the request.

    Args:
        request_id (UUID):
        body (DeviceApprovalApproveRequestRequest):
        body (DeviceApprovalApproveRequestRequest):
        body (DeviceApprovalApproveRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorCodeResponse | ErrorResponse | MessageResponse
    """

    return sync_detailed(
        request_id=request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: DeviceApprovalApproveRequestRequest
    | DeviceApprovalApproveRequestRequest
    | DeviceApprovalApproveRequestRequest
    | Unset = UNSET,
) -> Response[ErrorCodeResponse | ErrorResponse | MessageResponse]:
    """Approve a new device

     Send the number shown on the new device. One wrong number ends the request.

    Args:
        request_id (UUID):
        body (DeviceApprovalApproveRequestRequest):
        body (DeviceApprovalApproveRequestRequest):
        body (DeviceApprovalApproveRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorCodeResponse | ErrorResponse | MessageResponse]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: DeviceApprovalApproveRequestRequest
    | DeviceApprovalApproveRequestRequest
    | DeviceApprovalApproveRequestRequest
    | Unset = UNSET,
) -> ErrorCodeResponse | ErrorResponse | MessageResponse | None:
    """Approve a new device

     Send the number shown on the new device. One wrong number ends the request.

    Args:
        request_id (UUID):
        body (DeviceApprovalApproveRequestRequest):
        body (DeviceApprovalApproveRequestRequest):
        body (DeviceApprovalApproveRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorCodeResponse | ErrorResponse | MessageResponse
    """

    return (
        await asyncio_detailed(
            request_id=request_id,
            client=client,
            body=body,
        )
    ).parsed
