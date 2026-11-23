from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.notification_channel_test_request_request import (
    NotificationChannelTestRequestRequest,
)
from ...models.notification_delivery import NotificationDelivery
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    app_id: UUID,
    id: int,
    *,
    body: NotificationChannelTestRequestRequest
    | NotificationChannelTestRequestRequest
    | NotificationChannelTestRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/apps/{app_id}/notifications/channels/{id}/test/".format(
            app_id=quote(str(app_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, NotificationChannelTestRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, NotificationChannelTestRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, NotificationChannelTestRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> NotificationDelivery | None:
    if response.status_code == 200:
        response_200 = NotificationDelivery.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[NotificationDelivery]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: NotificationChannelTestRequestRequest
    | NotificationChannelTestRequestRequest
    | NotificationChannelTestRequestRequest
    | Unset = UNSET,
) -> Response[NotificationDelivery]:
    """Send a test message through a channel

     Sends a clearly marked test message synchronously and records it as a test delivery. A failed send
    is reported in the returned delivery (status and error), not as an HTTP error.

    Args:
        app_id (UUID):
        id (int):
        body (NotificationChannelTestRequestRequest | Unset):
        body (NotificationChannelTestRequestRequest | Unset):
        body (NotificationChannelTestRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationDelivery]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: NotificationChannelTestRequestRequest
    | NotificationChannelTestRequestRequest
    | NotificationChannelTestRequestRequest
    | Unset = UNSET,
) -> NotificationDelivery | None:
    """Send a test message through a channel

     Sends a clearly marked test message synchronously and records it as a test delivery. A failed send
    is reported in the returned delivery (status and error), not as an HTTP error.

    Args:
        app_id (UUID):
        id (int):
        body (NotificationChannelTestRequestRequest | Unset):
        body (NotificationChannelTestRequestRequest | Unset):
        body (NotificationChannelTestRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationDelivery
    """

    return sync_detailed(
        app_id=app_id,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: NotificationChannelTestRequestRequest
    | NotificationChannelTestRequestRequest
    | NotificationChannelTestRequestRequest
    | Unset = UNSET,
) -> Response[NotificationDelivery]:
    """Send a test message through a channel

     Sends a clearly marked test message synchronously and records it as a test delivery. A failed send
    is reported in the returned delivery (status and error), not as an HTTP error.

    Args:
        app_id (UUID):
        id (int):
        body (NotificationChannelTestRequestRequest | Unset):
        body (NotificationChannelTestRequestRequest | Unset):
        body (NotificationChannelTestRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationDelivery]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: NotificationChannelTestRequestRequest
    | NotificationChannelTestRequestRequest
    | NotificationChannelTestRequestRequest
    | Unset = UNSET,
) -> NotificationDelivery | None:
    """Send a test message through a channel

     Sends a clearly marked test message synchronously and records it as a test delivery. A failed send
    is reported in the returned delivery (status and error), not as an HTTP error.

    Args:
        app_id (UUID):
        id (int):
        body (NotificationChannelTestRequestRequest | Unset):
        body (NotificationChannelTestRequestRequest | Unset):
        body (NotificationChannelTestRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationDelivery
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
