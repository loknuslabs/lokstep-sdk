from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.portal_checkout import PortalCheckout
from ...types import Response


def _get_kwargs(
    checkout_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/portal/checkout/{checkout_id}/".format(
            checkout_id=quote(str(checkout_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | PortalCheckout | None:
    if response.status_code == 200:
        response_200 = PortalCheckout.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | PortalCheckout]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    checkout_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Any | PortalCheckout]:
    """Check a purchase

     The state of the caller's own checkout. It stays `open` until Stripe's notice arrives, usually
    within seconds of the payment.

    Args:
        checkout_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PortalCheckout]
    """

    kwargs = _get_kwargs(
        checkout_id=checkout_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    checkout_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Any | PortalCheckout | None:
    """Check a purchase

     The state of the caller's own checkout. It stays `open` until Stripe's notice arrives, usually
    within seconds of the payment.

    Args:
        checkout_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PortalCheckout
    """

    return sync_detailed(
        checkout_id=checkout_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    checkout_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Any | PortalCheckout]:
    """Check a purchase

     The state of the caller's own checkout. It stays `open` until Stripe's notice arrives, usually
    within seconds of the payment.

    Args:
        checkout_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PortalCheckout]
    """

    kwargs = _get_kwargs(
        checkout_id=checkout_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    checkout_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Any | PortalCheckout | None:
    """Check a purchase

     The state of the caller's own checkout. It stays `open` until Stripe's notice arrives, usually
    within seconds of the payment.

    Args:
        checkout_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PortalCheckout
    """

    return (
        await asyncio_detailed(
            checkout_id=checkout_id,
            client=client,
        )
    ).parsed
