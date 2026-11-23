from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.notification_rule import NotificationRule
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    app_id: UUID,
    *,
    channel: int | Unset = UNSET,
    event_type: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["channel"] = channel

    params["event_type"] = event_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/apps/{app_id}/notifications/rules/".format(
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[NotificationRule] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = NotificationRule.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[NotificationRule]]:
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
    channel: int | Unset = UNSET,
    event_type: str | Unset = UNSET,
) -> Response[list[NotificationRule]]:
    """List notification rules

     Shared behavior: app scoping, the loknotify actor and error translation.

    Args:
        app_id (UUID):
        channel (int | Unset):
        event_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[NotificationRule]]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        channel=channel,
        event_type=event_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    channel: int | Unset = UNSET,
    event_type: str | Unset = UNSET,
) -> list[NotificationRule] | None:
    """List notification rules

     Shared behavior: app scoping, the loknotify actor and error translation.

    Args:
        app_id (UUID):
        channel (int | Unset):
        event_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[NotificationRule]
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
        channel=channel,
        event_type=event_type,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    channel: int | Unset = UNSET,
    event_type: str | Unset = UNSET,
) -> Response[list[NotificationRule]]:
    """List notification rules

     Shared behavior: app scoping, the loknotify actor and error translation.

    Args:
        app_id (UUID):
        channel (int | Unset):
        event_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[NotificationRule]]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        channel=channel,
        event_type=event_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    channel: int | Unset = UNSET,
    event_type: str | Unset = UNSET,
) -> list[NotificationRule] | None:
    """List notification rules

     Shared behavior: app scoping, the loknotify actor and error translation.

    Args:
        app_id (UUID):
        channel (int | Unset):
        event_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[NotificationRule]
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            channel=channel,
            event_type=event_type,
        )
    ).parsed
