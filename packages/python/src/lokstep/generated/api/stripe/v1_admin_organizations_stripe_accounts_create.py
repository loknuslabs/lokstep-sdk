from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paginated_stripe_account_list import PaginatedStripeAccountList
from ...models.stripe_account import StripeAccount
from ...models.stripe_account_connect_request import StripeAccountConnectRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    *,
    body: StripeAccountConnectRequest
    | StripeAccountConnectRequest
    | StripeAccountConnectRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/organizations/{organization_id}/stripe-accounts/".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    if isinstance(body, StripeAccountConnectRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, StripeAccountConnectRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, StripeAccountConnectRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedStripeAccountList | StripeAccount | None:
    if response.status_code == 200:
        response_200 = PaginatedStripeAccountList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = StripeAccount.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedStripeAccountList | StripeAccount]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StripeAccountConnectRequest
    | StripeAccountConnectRequest
    | StripeAccountConnectRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedStripeAccountList | StripeAccount]:
    """List or create Stripe Connect accounts (admin only)

     ADMIN ONLY: List or create connected Stripe accounts for the selected organization.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedStripeAccountList | StripeAccount]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        body=body,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StripeAccountConnectRequest
    | StripeAccountConnectRequest
    | StripeAccountConnectRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedStripeAccountList | StripeAccount | None:
    """List or create Stripe Connect accounts (admin only)

     ADMIN ONLY: List or create connected Stripe accounts for the selected organization.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedStripeAccountList | StripeAccount
    """

    return sync_detailed(
        organization_id=organization_id,
        client=client,
        body=body,
        page=page,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StripeAccountConnectRequest
    | StripeAccountConnectRequest
    | StripeAccountConnectRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedStripeAccountList | StripeAccount]:
    """List or create Stripe Connect accounts (admin only)

     ADMIN ONLY: List or create connected Stripe accounts for the selected organization.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedStripeAccountList | StripeAccount]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        body=body,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StripeAccountConnectRequest
    | StripeAccountConnectRequest
    | StripeAccountConnectRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedStripeAccountList | StripeAccount | None:
    """List or create Stripe Connect accounts (admin only)

     ADMIN ONLY: List or create connected Stripe accounts for the selected organization.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.
        body (StripeAccountConnectRequest): Internal serializer for persisting OAuth tokens after
            Connect callback.
            Tokens are write-only and never returned in API responses.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedStripeAccountList | StripeAccount
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            client=client,
            body=body,
            page=page,
        )
    ).parsed
