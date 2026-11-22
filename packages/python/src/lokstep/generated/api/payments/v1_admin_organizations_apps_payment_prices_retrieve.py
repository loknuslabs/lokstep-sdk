from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.payment_price import PaymentPrice
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/payment-prices/{id}/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaymentPrice | None:
    if response.status_code == 200:
        response_200 = PaymentPrice.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaymentPrice]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: UUID,
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PaymentPrice]:
    """Retrieve a payment price (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentPrice]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: UUID,
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> PaymentPrice | None:
    """Retrieve a payment price (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentPrice
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PaymentPrice]:
    """Retrieve a payment price (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentPrice]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> PaymentPrice | None:
    """Retrieve a payment price (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentPrice
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            id=id,
            client=client,
        )
    ).parsed
