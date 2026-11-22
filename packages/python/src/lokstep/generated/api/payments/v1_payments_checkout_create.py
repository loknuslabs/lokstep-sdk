from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.checkout_session_request import CheckoutSessionRequest
from ...models.checkout_session_response import CheckoutSessionResponse
from typing import cast


def _get_kwargs(
    *,
    body: CheckoutSessionRequest | CheckoutSessionRequest | CheckoutSessionRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/payments/checkout/",
    }

    if isinstance(body, CheckoutSessionRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CheckoutSessionRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, CheckoutSessionRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CheckoutSessionResponse | None:
    if response.status_code == 200:
        response_200 = CheckoutSessionResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CheckoutSessionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CheckoutSessionRequest | CheckoutSessionRequest | CheckoutSessionRequest | Unset = UNSET,
) -> Response[CheckoutSessionResponse]:
    """Create Stripe Checkout Session

     Create a Stripe Checkout Session for a one-time app purchase.

    Args:
        body (CheckoutSessionRequest):
        body (CheckoutSessionRequest):
        body (CheckoutSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckoutSessionResponse]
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
    body: CheckoutSessionRequest | CheckoutSessionRequest | CheckoutSessionRequest | Unset = UNSET,
) -> CheckoutSessionResponse | None:
    """Create Stripe Checkout Session

     Create a Stripe Checkout Session for a one-time app purchase.

    Args:
        body (CheckoutSessionRequest):
        body (CheckoutSessionRequest):
        body (CheckoutSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckoutSessionResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CheckoutSessionRequest | CheckoutSessionRequest | CheckoutSessionRequest | Unset = UNSET,
) -> Response[CheckoutSessionResponse]:
    """Create Stripe Checkout Session

     Create a Stripe Checkout Session for a one-time app purchase.

    Args:
        body (CheckoutSessionRequest):
        body (CheckoutSessionRequest):
        body (CheckoutSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckoutSessionResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CheckoutSessionRequest | CheckoutSessionRequest | CheckoutSessionRequest | Unset = UNSET,
) -> CheckoutSessionResponse | None:
    """Create Stripe Checkout Session

     Create a Stripe Checkout Session for a one-time app purchase.

    Args:
        body (CheckoutSessionRequest):
        body (CheckoutSessionRequest):
        body (CheckoutSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckoutSessionResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
