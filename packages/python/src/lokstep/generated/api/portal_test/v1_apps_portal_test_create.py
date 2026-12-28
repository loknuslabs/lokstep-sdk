from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.portal_test_start_request import PortalTestStartRequest
from ...models.portal_test_started import PortalTestStarted
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: UUID,
    *,
    body: PortalTestStartRequest | PortalTestStartRequest | PortalTestStartRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/apps/{app_id}/portal-test/".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    if isinstance(body, PortalTestStartRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | PortalTestStarted | None:
    if response.status_code == 200:
        response_200 = PortalTestStarted.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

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
) -> Response[Any | PortalTestStarted]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PortalTestStartRequest | PortalTestStartRequest | PortalTestStartRequest | Unset = UNSET,
) -> Response[Any | PortalTestStarted]:
    """Run one case of the portal test

     Opens a page in Stripe's test mode, in place of an earlier run of the same case. `refunded` refunds
    the successful test payment instead and has no page. Stripe comes back to `return_url` with
    `portal_test` set to the case. No real license, payment or beta place is touched.

    Args:
        app_id (UUID):
        body (PortalTestStartRequest):
        body (PortalTestStartRequest):
        body (PortalTestStartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PortalTestStarted]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PortalTestStartRequest | PortalTestStartRequest | PortalTestStartRequest | Unset = UNSET,
) -> Any | PortalTestStarted | None:
    """Run one case of the portal test

     Opens a page in Stripe's test mode, in place of an earlier run of the same case. `refunded` refunds
    the successful test payment instead and has no page. Stripe comes back to `return_url` with
    `portal_test` set to the case. No real license, payment or beta place is touched.

    Args:
        app_id (UUID):
        body (PortalTestStartRequest):
        body (PortalTestStartRequest):
        body (PortalTestStartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PortalTestStarted
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PortalTestStartRequest | PortalTestStartRequest | PortalTestStartRequest | Unset = UNSET,
) -> Response[Any | PortalTestStarted]:
    """Run one case of the portal test

     Opens a page in Stripe's test mode, in place of an earlier run of the same case. `refunded` refunds
    the successful test payment instead and has no page. Stripe comes back to `return_url` with
    `portal_test` set to the case. No real license, payment or beta place is touched.

    Args:
        app_id (UUID):
        body (PortalTestStartRequest):
        body (PortalTestStartRequest):
        body (PortalTestStartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PortalTestStarted]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PortalTestStartRequest | PortalTestStartRequest | PortalTestStartRequest | Unset = UNSET,
) -> Any | PortalTestStarted | None:
    """Run one case of the portal test

     Opens a page in Stripe's test mode, in place of an earlier run of the same case. `refunded` refunds
    the successful test payment instead and has no page. Stripe comes back to `return_url` with
    `portal_test` set to the case. No real license, payment or beta place is touched.

    Args:
        app_id (UUID):
        body (PortalTestStartRequest):
        body (PortalTestStartRequest):
        body (PortalTestStartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PortalTestStarted
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
