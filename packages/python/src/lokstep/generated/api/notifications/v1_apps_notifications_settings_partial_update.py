from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.notification_settings import NotificationSettings
from ...models.patched_notification_settings_update_request import (
    PatchedNotificationSettingsUpdateRequest,
)
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    app_id: UUID,
    *,
    body: PatchedNotificationSettingsUpdateRequest
    | PatchedNotificationSettingsUpdateRequest
    | PatchedNotificationSettingsUpdateRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/apps/{app_id}/notifications/settings/".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    if isinstance(body, PatchedNotificationSettingsUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PatchedNotificationSettingsUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, PatchedNotificationSettingsUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> NotificationSettings | None:
    if response.status_code == 200:
        response_200 = NotificationSettings.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[NotificationSettings]:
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
    body: PatchedNotificationSettingsUpdateRequest
    | PatchedNotificationSettingsUpdateRequest
    | PatchedNotificationSettingsUpdateRequest
    | Unset = UNSET,
) -> Response[NotificationSettings]:
    """Update notification settings

     Shared behavior: app scoping, the loknotify actor and error translation.

    Args:
        app_id (UUID):
        body (PatchedNotificationSettingsUpdateRequest | Unset):
        body (PatchedNotificationSettingsUpdateRequest | Unset):
        body (PatchedNotificationSettingsUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationSettings]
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
    body: PatchedNotificationSettingsUpdateRequest
    | PatchedNotificationSettingsUpdateRequest
    | PatchedNotificationSettingsUpdateRequest
    | Unset = UNSET,
) -> NotificationSettings | None:
    """Update notification settings

     Shared behavior: app scoping, the loknotify actor and error translation.

    Args:
        app_id (UUID):
        body (PatchedNotificationSettingsUpdateRequest | Unset):
        body (PatchedNotificationSettingsUpdateRequest | Unset):
        body (PatchedNotificationSettingsUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationSettings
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
    body: PatchedNotificationSettingsUpdateRequest
    | PatchedNotificationSettingsUpdateRequest
    | PatchedNotificationSettingsUpdateRequest
    | Unset = UNSET,
) -> Response[NotificationSettings]:
    """Update notification settings

     Shared behavior: app scoping, the loknotify actor and error translation.

    Args:
        app_id (UUID):
        body (PatchedNotificationSettingsUpdateRequest | Unset):
        body (PatchedNotificationSettingsUpdateRequest | Unset):
        body (PatchedNotificationSettingsUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationSettings]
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
    body: PatchedNotificationSettingsUpdateRequest
    | PatchedNotificationSettingsUpdateRequest
    | PatchedNotificationSettingsUpdateRequest
    | Unset = UNSET,
) -> NotificationSettings | None:
    """Update notification settings

     Shared behavior: app scoping, the loknotify actor and error translation.

    Args:
        app_id (UUID):
        body (PatchedNotificationSettingsUpdateRequest | Unset):
        body (PatchedNotificationSettingsUpdateRequest | Unset):
        body (PatchedNotificationSettingsUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationSettings
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
