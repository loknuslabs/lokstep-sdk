from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paginated_payment_list import PaginatedPaymentList
from ...models.payment import Payment
from ...models.payment_request import PaymentRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    *,
    body: PaymentRequest | PaymentRequest | PaymentRequest | Unset = UNSET,
    page: int | Unset = UNSET,
    payment_status: str | Unset = UNSET,
    user: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["page"] = page

    params["payment_status"] = payment_status

    params["user"] = user

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/payments/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    if isinstance(body, PaymentRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PaymentRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, PaymentRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedPaymentList | Payment | None:
    if response.status_code == 200:
        response_200 = PaginatedPaymentList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = Payment.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedPaymentList | Payment]:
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
    body: PaymentRequest | PaymentRequest | PaymentRequest | Unset = UNSET,
    page: int | Unset = UNSET,
    payment_status: str | Unset = UNSET,
    user: str | Unset = UNSET,
) -> Response[PaginatedPaymentList | Payment]:
    """List or create payments (admin only)

     ADMIN ONLY: List or create payments for the selected application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        page (int | Unset):
        payment_status (str | Unset):
        user (str | Unset):
        body (PaymentRequest):
        body (PaymentRequest):
        body (PaymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedPaymentList | Payment]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
        page=page,
        payment_status=payment_status,
        user=user,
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
    body: PaymentRequest | PaymentRequest | PaymentRequest | Unset = UNSET,
    page: int | Unset = UNSET,
    payment_status: str | Unset = UNSET,
    user: str | Unset = UNSET,
) -> PaginatedPaymentList | Payment | None:
    """List or create payments (admin only)

     ADMIN ONLY: List or create payments for the selected application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        page (int | Unset):
        payment_status (str | Unset):
        user (str | Unset):
        body (PaymentRequest):
        body (PaymentRequest):
        body (PaymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedPaymentList | Payment
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
        body=body,
        page=page,
        payment_status=payment_status,
        user=user,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PaymentRequest | PaymentRequest | PaymentRequest | Unset = UNSET,
    page: int | Unset = UNSET,
    payment_status: str | Unset = UNSET,
    user: str | Unset = UNSET,
) -> Response[PaginatedPaymentList | Payment]:
    """List or create payments (admin only)

     ADMIN ONLY: List or create payments for the selected application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        page (int | Unset):
        payment_status (str | Unset):
        user (str | Unset):
        body (PaymentRequest):
        body (PaymentRequest):
        body (PaymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedPaymentList | Payment]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
        page=page,
        payment_status=payment_status,
        user=user,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PaymentRequest | PaymentRequest | PaymentRequest | Unset = UNSET,
    page: int | Unset = UNSET,
    payment_status: str | Unset = UNSET,
    user: str | Unset = UNSET,
) -> PaginatedPaymentList | Payment | None:
    """List or create payments (admin only)

     ADMIN ONLY: List or create payments for the selected application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        page (int | Unset):
        payment_status (str | Unset):
        user (str | Unset):
        body (PaymentRequest):
        body (PaymentRequest):
        body (PaymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedPaymentList | Payment
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
            body=body,
            page=page,
            payment_status=payment_status,
            user=user,
        )
    ).parsed
