from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paginated_stripe_account_list import PaginatedStripeAccountList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["organization"] = organization

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/stripe-accounts/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedStripeAccountList | None:
    if response.status_code == 200:
        response_200 = PaginatedStripeAccountList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedStripeAccountList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedStripeAccountList]:
    """List Stripe Connect accounts (non-admin)

     NON-ADMIN: List Stripe accounts for organizations you belong to.

    Args:
        organization (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedStripeAccountList]
    """

    kwargs = _get_kwargs(
        organization=organization,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedStripeAccountList | None:
    """List Stripe Connect accounts (non-admin)

     NON-ADMIN: List Stripe accounts for organizations you belong to.

    Args:
        organization (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedStripeAccountList
    """

    return sync_detailed(
        client=client,
        organization=organization,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedStripeAccountList]:
    """List Stripe Connect accounts (non-admin)

     NON-ADMIN: List Stripe accounts for organizations you belong to.

    Args:
        organization (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedStripeAccountList]
    """

    kwargs = _get_kwargs(
        organization=organization,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedStripeAccountList | None:
    """List Stripe Connect accounts (non-admin)

     NON-ADMIN: List Stripe accounts for organizations you belong to.

    Args:
        organization (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedStripeAccountList
    """

    return (
        await asyncio_detailed(
            client=client,
            organization=organization,
            page=page,
        )
    ).parsed
