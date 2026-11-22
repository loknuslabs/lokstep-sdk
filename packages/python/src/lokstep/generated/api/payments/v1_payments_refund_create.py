from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.process_refund_request import ProcessRefundRequest
from ...models.process_refund_response import ProcessRefundResponse
from typing import cast


def _get_kwargs(
    *,
    body: ProcessRefundRequest | ProcessRefundRequest | ProcessRefundRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/payments/refund/",
    }

    if isinstance(body, ProcessRefundRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, ProcessRefundRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, ProcessRefundRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ProcessRefundResponse | None:
    if response.status_code == 200:
        response_200 = ProcessRefundResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ProcessRefundResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ProcessRefundRequest | ProcessRefundRequest | ProcessRefundRequest | Unset = UNSET,
) -> Response[ProcessRefundResponse]:
    """Process a payment refund (non-admin)

     NON-ADMIN: Refund a completed payment. Requires organization owner/admin access.

    Args:
        body (ProcessRefundRequest):
        body (ProcessRefundRequest):
        body (ProcessRefundRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProcessRefundResponse]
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
    body: ProcessRefundRequest | ProcessRefundRequest | ProcessRefundRequest | Unset = UNSET,
) -> ProcessRefundResponse | None:
    """Process a payment refund (non-admin)

     NON-ADMIN: Refund a completed payment. Requires organization owner/admin access.

    Args:
        body (ProcessRefundRequest):
        body (ProcessRefundRequest):
        body (ProcessRefundRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProcessRefundResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ProcessRefundRequest | ProcessRefundRequest | ProcessRefundRequest | Unset = UNSET,
) -> Response[ProcessRefundResponse]:
    """Process a payment refund (non-admin)

     NON-ADMIN: Refund a completed payment. Requires organization owner/admin access.

    Args:
        body (ProcessRefundRequest):
        body (ProcessRefundRequest):
        body (ProcessRefundRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProcessRefundResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ProcessRefundRequest | ProcessRefundRequest | ProcessRefundRequest | Unset = UNSET,
) -> ProcessRefundResponse | None:
    """Process a payment refund (non-admin)

     NON-ADMIN: Refund a completed payment. Requires organization owner/admin access.

    Args:
        body (ProcessRefundRequest):
        body (ProcessRefundRequest):
        body (ProcessRefundRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProcessRefundResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
