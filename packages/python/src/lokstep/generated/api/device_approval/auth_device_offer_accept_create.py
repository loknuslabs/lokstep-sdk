from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_offer_accept_request_request import DeviceOfferAcceptRequestRequest
from ...models.device_offer_accept_response import DeviceOfferAcceptResponse
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DeviceOfferAcceptRequestRequest
    | DeviceOfferAcceptRequestRequest
    | DeviceOfferAcceptRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/device/offer/accept",
    }

    if isinstance(body, DeviceOfferAcceptRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceOfferAcceptResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = DeviceOfferAcceptResponse.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeviceOfferAcceptResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: DeviceOfferAcceptRequestRequest
    | DeviceOfferAcceptRequestRequest
    | DeviceOfferAcceptRequestRequest
    | Unset = UNSET,
) -> Response[DeviceOfferAcceptResponse | ErrorResponse]:
    """Accept an offer on the new device

     Trades the scanned code for a secret, once. Then check `auth/device/status` with it.

    Args:
        body (DeviceOfferAcceptRequestRequest):
        body (DeviceOfferAcceptRequestRequest):
        body (DeviceOfferAcceptRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceOfferAcceptResponse | ErrorResponse]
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
    body: DeviceOfferAcceptRequestRequest
    | DeviceOfferAcceptRequestRequest
    | DeviceOfferAcceptRequestRequest
    | Unset = UNSET,
) -> DeviceOfferAcceptResponse | ErrorResponse | None:
    """Accept an offer on the new device

     Trades the scanned code for a secret, once. Then check `auth/device/status` with it.

    Args:
        body (DeviceOfferAcceptRequestRequest):
        body (DeviceOfferAcceptRequestRequest):
        body (DeviceOfferAcceptRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceOfferAcceptResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: DeviceOfferAcceptRequestRequest
    | DeviceOfferAcceptRequestRequest
    | DeviceOfferAcceptRequestRequest
    | Unset = UNSET,
) -> Response[DeviceOfferAcceptResponse | ErrorResponse]:
    """Accept an offer on the new device

     Trades the scanned code for a secret, once. Then check `auth/device/status` with it.

    Args:
        body (DeviceOfferAcceptRequestRequest):
        body (DeviceOfferAcceptRequestRequest):
        body (DeviceOfferAcceptRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceOfferAcceptResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: DeviceOfferAcceptRequestRequest
    | DeviceOfferAcceptRequestRequest
    | DeviceOfferAcceptRequestRequest
    | Unset = UNSET,
) -> DeviceOfferAcceptResponse | ErrorResponse | None:
    """Accept an offer on the new device

     Trades the scanned code for a secret, once. Then check `auth/device/status` with it.

    Args:
        body (DeviceOfferAcceptRequestRequest):
        body (DeviceOfferAcceptRequestRequest):
        body (DeviceOfferAcceptRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceOfferAcceptResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
