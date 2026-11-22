from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paginated_payment_price_list import PaginatedPaymentPriceList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    product: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["app"] = app

    params["organization"] = organization

    params["page"] = page

    params["product"] = product

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/payment-prices/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedPaymentPriceList | None:
    if response.status_code == 200:
        response_200 = PaginatedPaymentPriceList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedPaymentPriceList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    product: str | Unset = UNSET,
) -> Response[PaginatedPaymentPriceList]:
    """List payment prices (non-admin)

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        product (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedPaymentPriceList]
    """

    kwargs = _get_kwargs(
        app=app,
        organization=organization,
        page=page,
        product=product,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    product: str | Unset = UNSET,
) -> PaginatedPaymentPriceList | None:
    """List payment prices (non-admin)

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        product (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedPaymentPriceList
    """

    return sync_detailed(
        client=client,
        app=app,
        organization=organization,
        page=page,
        product=product,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    product: str | Unset = UNSET,
) -> Response[PaginatedPaymentPriceList]:
    """List payment prices (non-admin)

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        product (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedPaymentPriceList]
    """

    kwargs = _get_kwargs(
        app=app,
        organization=organization,
        page=page,
        product=product,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    product: str | Unset = UNSET,
) -> PaginatedPaymentPriceList | None:
    """List payment prices (non-admin)

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        product (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedPaymentPriceList
    """

    return (
        await asyncio_detailed(
            client=client,
            app=app,
            organization=organization,
            page=page,
            product=product,
        )
    ).parsed
