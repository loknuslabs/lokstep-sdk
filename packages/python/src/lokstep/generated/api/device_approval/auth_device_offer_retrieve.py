from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_offer_details_response import DeviceOfferDetailsResponse
from ...models.error_code_response import ErrorCodeResponse
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    request_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/auth/device/offer/{request_id}".format(
            request_id=quote(str(request_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceOfferDetailsResponse | ErrorCodeResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = DeviceOfferDetailsResponse.from_dict(response.json())

        return response_200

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
) -> Response[DeviceOfferDetailsResponse | ErrorCodeResponse | ErrorResponse]:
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
) -> Response[DeviceOfferDetailsResponse | ErrorCodeResponse | ErrorResponse]:
    """Check an offer

     When `claimed`, show `device_name` and ask whether to allow it.

    Args:
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceOfferDetailsResponse | ErrorCodeResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> DeviceOfferDetailsResponse | ErrorCodeResponse | ErrorResponse | None:
    """Check an offer

     When `claimed`, show `device_name` and ask whether to allow it.

    Args:
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceOfferDetailsResponse | ErrorCodeResponse | ErrorResponse
    """

    return sync_detailed(
        request_id=request_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DeviceOfferDetailsResponse | ErrorCodeResponse | ErrorResponse]:
    """Check an offer

     When `claimed`, show `device_name` and ask whether to allow it.

    Args:
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceOfferDetailsResponse | ErrorCodeResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> DeviceOfferDetailsResponse | ErrorCodeResponse | ErrorResponse | None:
    """Check an offer

     When `claimed`, show `device_name` and ask whether to allow it.

    Args:
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceOfferDetailsResponse | ErrorCodeResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            request_id=request_id,
            client=client,
        )
    ).parsed
