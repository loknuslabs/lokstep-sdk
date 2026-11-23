from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.notification_preview_request_request import NotificationPreviewRequestRequest
from ...models.notification_preview_response import NotificationPreviewResponse
from typing import cast
from uuid import UUID


def _get_kwargs(
    app_id: UUID,
    *,
    body: NotificationPreviewRequestRequest
    | NotificationPreviewRequestRequest
    | NotificationPreviewRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/apps/{app_id}/notifications/preview/".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    if isinstance(body, NotificationPreviewRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, NotificationPreviewRequestRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, NotificationPreviewRequestRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> NotificationPreviewResponse | None:
    if response.status_code == 200:
        response_200 = NotificationPreviewResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[NotificationPreviewResponse]:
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
    body: NotificationPreviewRequestRequest
    | NotificationPreviewRequestRequest
    | NotificationPreviewRequestRequest
    | Unset = UNSET,
) -> Response[NotificationPreviewResponse]:
    """Preview a message

     Renders the message with sample (or supplied) context and returns the exact payload and a provider
    specific preview, without sending or saving anything.

    Args:
        app_id (UUID):
        body (NotificationPreviewRequestRequest):
        body (NotificationPreviewRequestRequest):
        body (NotificationPreviewRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationPreviewResponse]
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
    body: NotificationPreviewRequestRequest
    | NotificationPreviewRequestRequest
    | NotificationPreviewRequestRequest
    | Unset = UNSET,
) -> NotificationPreviewResponse | None:
    """Preview a message

     Renders the message with sample (or supplied) context and returns the exact payload and a provider
    specific preview, without sending or saving anything.

    Args:
        app_id (UUID):
        body (NotificationPreviewRequestRequest):
        body (NotificationPreviewRequestRequest):
        body (NotificationPreviewRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationPreviewResponse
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
    body: NotificationPreviewRequestRequest
    | NotificationPreviewRequestRequest
    | NotificationPreviewRequestRequest
    | Unset = UNSET,
) -> Response[NotificationPreviewResponse]:
    """Preview a message

     Renders the message with sample (or supplied) context and returns the exact payload and a provider
    specific preview, without sending or saving anything.

    Args:
        app_id (UUID):
        body (NotificationPreviewRequestRequest):
        body (NotificationPreviewRequestRequest):
        body (NotificationPreviewRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationPreviewResponse]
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
    body: NotificationPreviewRequestRequest
    | NotificationPreviewRequestRequest
    | NotificationPreviewRequestRequest
    | Unset = UNSET,
) -> NotificationPreviewResponse | None:
    """Preview a message

     Renders the message with sample (or supplied) context and returns the exact payload and a provider
    specific preview, without sending or saving anything.

    Args:
        app_id (UUID):
        body (NotificationPreviewRequestRequest):
        body (NotificationPreviewRequestRequest):
        body (NotificationPreviewRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationPreviewResponse
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
