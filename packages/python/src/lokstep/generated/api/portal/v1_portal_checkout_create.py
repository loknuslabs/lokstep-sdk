from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.portal_checkout_start_request import PortalCheckoutStartRequest
from ...models.portal_checkout_started import PortalCheckoutStarted
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PortalCheckoutStartRequest
    | PortalCheckoutStartRequest
    | PortalCheckoutStartRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/portal/checkout/",
    }

    if isinstance(body, PortalCheckoutStartRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | PortalCheckoutStarted | None:
    if response.status_code == 201:
        response_201 = PortalCheckoutStarted.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | PortalCheckoutStarted]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PortalCheckoutStartRequest
    | PortalCheckoutStartRequest
    | PortalCheckoutStartRequest
    | Unset = UNSET,
) -> Response[Any | PortalCheckoutStarted]:
    """Start buying a license

     Opens a Stripe page and returns its address. Stripe comes back to `return_url` with `checkout` set
    to the checkout's id, and with `canceled=1` when the customer left without paying. An earlier page
    of the caller for this app stops working.

    Args:
        body (PortalCheckoutStartRequest):
        body (PortalCheckoutStartRequest):
        body (PortalCheckoutStartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PortalCheckoutStarted]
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
    body: PortalCheckoutStartRequest
    | PortalCheckoutStartRequest
    | PortalCheckoutStartRequest
    | Unset = UNSET,
) -> Any | PortalCheckoutStarted | None:
    """Start buying a license

     Opens a Stripe page and returns its address. Stripe comes back to `return_url` with `checkout` set
    to the checkout's id, and with `canceled=1` when the customer left without paying. An earlier page
    of the caller for this app stops working.

    Args:
        body (PortalCheckoutStartRequest):
        body (PortalCheckoutStartRequest):
        body (PortalCheckoutStartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PortalCheckoutStarted
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PortalCheckoutStartRequest
    | PortalCheckoutStartRequest
    | PortalCheckoutStartRequest
    | Unset = UNSET,
) -> Response[Any | PortalCheckoutStarted]:
    """Start buying a license

     Opens a Stripe page and returns its address. Stripe comes back to `return_url` with `checkout` set
    to the checkout's id, and with `canceled=1` when the customer left without paying. An earlier page
    of the caller for this app stops working.

    Args:
        body (PortalCheckoutStartRequest):
        body (PortalCheckoutStartRequest):
        body (PortalCheckoutStartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PortalCheckoutStarted]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PortalCheckoutStartRequest
    | PortalCheckoutStartRequest
    | PortalCheckoutStartRequest
    | Unset = UNSET,
) -> Any | PortalCheckoutStarted | None:
    """Start buying a license

     Opens a Stripe page and returns its address. Stripe comes back to `return_url` with `checkout` set
    to the checkout's id, and with `canceled=1` when the customer left without paying. An earlier page
    of the caller for this app stops working.

    Args:
        body (PortalCheckoutStartRequest):
        body (PortalCheckoutStartRequest):
        body (PortalCheckoutStartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PortalCheckoutStarted
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
