from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.notification_channel import NotificationChannel
from ...models.notification_channel_create_request import NotificationChannelCreateRequest
from typing import cast
from uuid import UUID


def _get_kwargs(
    app_id: UUID,
    *,
    body: NotificationChannelCreateRequest
    | NotificationChannelCreateRequest
    | NotificationChannelCreateRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/apps/{app_id}/notifications/channels/".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    if isinstance(body, NotificationChannelCreateRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, NotificationChannelCreateRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, NotificationChannelCreateRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> NotificationChannel | None:
    if response.status_code == 201:
        response_201 = NotificationChannel.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[NotificationChannel]:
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
    body: NotificationChannelCreateRequest
    | NotificationChannelCreateRequest
    | NotificationChannelCreateRequest
    | Unset = UNSET,
) -> Response[NotificationChannel]:
    """Create a notification channel

     Creates a channel, for example a Discord webhook. A channel can have many rules, and an application
    can have many channels. The webhook URL is write-only.

    Args:
        app_id (UUID):
        body (NotificationChannelCreateRequest):
        body (NotificationChannelCreateRequest):
        body (NotificationChannelCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationChannel]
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
    body: NotificationChannelCreateRequest
    | NotificationChannelCreateRequest
    | NotificationChannelCreateRequest
    | Unset = UNSET,
) -> NotificationChannel | None:
    """Create a notification channel

     Creates a channel, for example a Discord webhook. A channel can have many rules, and an application
    can have many channels. The webhook URL is write-only.

    Args:
        app_id (UUID):
        body (NotificationChannelCreateRequest):
        body (NotificationChannelCreateRequest):
        body (NotificationChannelCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationChannel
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
    body: NotificationChannelCreateRequest
    | NotificationChannelCreateRequest
    | NotificationChannelCreateRequest
    | Unset = UNSET,
) -> Response[NotificationChannel]:
    """Create a notification channel

     Creates a channel, for example a Discord webhook. A channel can have many rules, and an application
    can have many channels. The webhook URL is write-only.

    Args:
        app_id (UUID):
        body (NotificationChannelCreateRequest):
        body (NotificationChannelCreateRequest):
        body (NotificationChannelCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationChannel]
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
    body: NotificationChannelCreateRequest
    | NotificationChannelCreateRequest
    | NotificationChannelCreateRequest
    | Unset = UNSET,
) -> NotificationChannel | None:
    """Create a notification channel

     Creates a channel, for example a Discord webhook. A channel can have many rules, and an application
    can have many channels. The webhook URL is write-only.

    Args:
        app_id (UUID):
        body (NotificationChannelCreateRequest):
        body (NotificationChannelCreateRequest):
        body (NotificationChannelCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationChannel
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
