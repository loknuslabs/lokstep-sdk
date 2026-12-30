from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_key_sign_in_request_request import DeviceKeySignInRequestRequest
from ...models.device_key_sign_in_response import DeviceKeySignInResponse
from ...models.error_code_response import ErrorCodeResponse
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DeviceKeySignInRequestRequest
    | DeviceKeySignInRequestRequest
    | DeviceKeySignInRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/device-key/sign-in",
    }

    if isinstance(body, DeviceKeySignInRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceKeySignInResponse | ErrorCodeResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = DeviceKeySignInResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorCodeResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorCodeResponse.from_dict(response.json())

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
) -> Response[DeviceKeySignInResponse | ErrorCodeResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: DeviceKeySignInRequestRequest
    | DeviceKeySignInRequestRequest
    | DeviceKeySignInRequestRequest
    | Unset = UNSET,
) -> Response[DeviceKeySignInResponse | ErrorCodeResponse | ErrorResponse]:
    """Sign in with a saved device's key

     Returns tokens and the next key. The key that was sent stops working, apart from a minute for a
    retry when the answer did not arrive. Using an older key cancels the device and signs it out.

    Args:
        body (DeviceKeySignInRequestRequest):
        body (DeviceKeySignInRequestRequest):
        body (DeviceKeySignInRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceKeySignInResponse | ErrorCodeResponse | ErrorResponse]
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
    body: DeviceKeySignInRequestRequest
    | DeviceKeySignInRequestRequest
    | DeviceKeySignInRequestRequest
    | Unset = UNSET,
) -> DeviceKeySignInResponse | ErrorCodeResponse | ErrorResponse | None:
    """Sign in with a saved device's key

     Returns tokens and the next key. The key that was sent stops working, apart from a minute for a
    retry when the answer did not arrive. Using an older key cancels the device and signs it out.

    Args:
        body (DeviceKeySignInRequestRequest):
        body (DeviceKeySignInRequestRequest):
        body (DeviceKeySignInRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceKeySignInResponse | ErrorCodeResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: DeviceKeySignInRequestRequest
    | DeviceKeySignInRequestRequest
    | DeviceKeySignInRequestRequest
    | Unset = UNSET,
) -> Response[DeviceKeySignInResponse | ErrorCodeResponse | ErrorResponse]:
    """Sign in with a saved device's key

     Returns tokens and the next key. The key that was sent stops working, apart from a minute for a
    retry when the answer did not arrive. Using an older key cancels the device and signs it out.

    Args:
        body (DeviceKeySignInRequestRequest):
        body (DeviceKeySignInRequestRequest):
        body (DeviceKeySignInRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceKeySignInResponse | ErrorCodeResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: DeviceKeySignInRequestRequest
    | DeviceKeySignInRequestRequest
    | DeviceKeySignInRequestRequest
    | Unset = UNSET,
) -> DeviceKeySignInResponse | ErrorCodeResponse | ErrorResponse | None:
    """Sign in with a saved device's key

     Returns tokens and the next key. The key that was sent stops working, apart from a minute for a
    retry when the answer did not arrive. Using an older key cancels the device and signs it out.

    Args:
        body (DeviceKeySignInRequestRequest):
        body (DeviceKeySignInRequestRequest):
        body (DeviceKeySignInRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceKeySignInResponse | ErrorCodeResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
