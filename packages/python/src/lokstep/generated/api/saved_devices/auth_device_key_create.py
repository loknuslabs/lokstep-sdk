from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_key_response import DeviceKeyResponse
from ...models.device_key_save_request_request import DeviceKeySaveRequestRequest
from ...models.error_code_response import ErrorCodeResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DeviceKeySaveRequestRequest
    | DeviceKeySaveRequestRequest
    | DeviceKeySaveRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/device-key",
    }

    if isinstance(body, DeviceKeySaveRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceKeyResponse | ErrorCodeResponse | None:
    if response.status_code == 201:
        response_201 = DeviceKeyResponse.from_dict(response.json())

        return response_201

    if response.status_code == 403:
        response_403 = ErrorCodeResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeviceKeyResponse | ErrorCodeResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DeviceKeySaveRequestRequest
    | DeviceKeySaveRequestRequest
    | DeviceKeySaveRequestRequest
    | Unset = UNSET,
) -> Response[DeviceKeyResponse | ErrorCodeResponse]:
    """Save this device

     Gives the current session's device a key that signs it in without the password or second factor.
    Needs a sign-in from the last 10 minutes, or a fresh check (`POST auth/confirm`).

    Args:
        body (DeviceKeySaveRequestRequest | Unset):
        body (DeviceKeySaveRequestRequest | Unset):
        body (DeviceKeySaveRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceKeyResponse | ErrorCodeResponse]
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
    body: DeviceKeySaveRequestRequest
    | DeviceKeySaveRequestRequest
    | DeviceKeySaveRequestRequest
    | Unset = UNSET,
) -> DeviceKeyResponse | ErrorCodeResponse | None:
    """Save this device

     Gives the current session's device a key that signs it in without the password or second factor.
    Needs a sign-in from the last 10 minutes, or a fresh check (`POST auth/confirm`).

    Args:
        body (DeviceKeySaveRequestRequest | Unset):
        body (DeviceKeySaveRequestRequest | Unset):
        body (DeviceKeySaveRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceKeyResponse | ErrorCodeResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DeviceKeySaveRequestRequest
    | DeviceKeySaveRequestRequest
    | DeviceKeySaveRequestRequest
    | Unset = UNSET,
) -> Response[DeviceKeyResponse | ErrorCodeResponse]:
    """Save this device

     Gives the current session's device a key that signs it in without the password or second factor.
    Needs a sign-in from the last 10 minutes, or a fresh check (`POST auth/confirm`).

    Args:
        body (DeviceKeySaveRequestRequest | Unset):
        body (DeviceKeySaveRequestRequest | Unset):
        body (DeviceKeySaveRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceKeyResponse | ErrorCodeResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: DeviceKeySaveRequestRequest
    | DeviceKeySaveRequestRequest
    | DeviceKeySaveRequestRequest
    | Unset = UNSET,
) -> DeviceKeyResponse | ErrorCodeResponse | None:
    """Save this device

     Gives the current session's device a key that signs it in without the password or second factor.
    Needs a sign-in from the last 10 minutes, or a fresh check (`POST auth/confirm`).

    Args:
        body (DeviceKeySaveRequestRequest | Unset):
        body (DeviceKeySaveRequestRequest | Unset):
        body (DeviceKeySaveRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceKeyResponse | ErrorCodeResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
