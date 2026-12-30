from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.payment_price import PaymentPrice
from ...models.payment_price_sync_request import PaymentPriceSyncRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    *,
    body: PaymentPriceSyncRequest
    | PaymentPriceSyncRequest
    | PaymentPriceSyncRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/payment-prices/sync/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
    }

    if isinstance(body, PaymentPriceSyncRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | list[PaymentPrice] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = PaymentPrice.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 202:
        response_202 = []
        _response_202 = response.json()
        for response_202_item_data in _response_202:
            response_202_item = PaymentPrice.from_dict(response_202_item_data)

            response_202.append(response_202_item)

        return response_202

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | list[PaymentPrice]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PaymentPriceSyncRequest
    | PaymentPriceSyncRequest
    | PaymentPriceSyncRequest
    | Unset = UNSET,
) -> Response[Any | list[PaymentPrice]]:
    """Synchronize payment prices from Stripe (admin only)

     With `stripe_price_id` that price is read at once. Without it all products are read in the
    background: the answer is 202 with the prices as they are now, so load them again a little later.
    One such sync runs per application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PaymentPriceSyncRequest):
        body (PaymentPriceSyncRequest):
        body (PaymentPriceSyncRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[PaymentPrice]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PaymentPriceSyncRequest
    | PaymentPriceSyncRequest
    | PaymentPriceSyncRequest
    | Unset = UNSET,
) -> Any | list[PaymentPrice] | None:
    """Synchronize payment prices from Stripe (admin only)

     With `stripe_price_id` that price is read at once. Without it all products are read in the
    background: the answer is 202 with the prices as they are now, so load them again a little later.
    One such sync runs per application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PaymentPriceSyncRequest):
        body (PaymentPriceSyncRequest):
        body (PaymentPriceSyncRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[PaymentPrice]
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PaymentPriceSyncRequest
    | PaymentPriceSyncRequest
    | PaymentPriceSyncRequest
    | Unset = UNSET,
) -> Response[Any | list[PaymentPrice]]:
    """Synchronize payment prices from Stripe (admin only)

     With `stripe_price_id` that price is read at once. Without it all products are read in the
    background: the answer is 202 with the prices as they are now, so load them again a little later.
    One such sync runs per application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PaymentPriceSyncRequest):
        body (PaymentPriceSyncRequest):
        body (PaymentPriceSyncRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[PaymentPrice]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PaymentPriceSyncRequest
    | PaymentPriceSyncRequest
    | PaymentPriceSyncRequest
    | Unset = UNSET,
) -> Any | list[PaymentPrice] | None:
    """Synchronize payment prices from Stripe (admin only)

     With `stripe_price_id` that price is read at once. Without it all products are read in the
    background: the answer is 202 with the prices as they are now, so load them again a little later.
    One such sync runs per application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PaymentPriceSyncRequest):
        body (PaymentPriceSyncRequest):
        body (PaymentPriceSyncRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[PaymentPrice]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
