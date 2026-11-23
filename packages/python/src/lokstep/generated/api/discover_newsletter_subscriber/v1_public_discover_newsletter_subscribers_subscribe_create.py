from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.public_newsletter_message import PublicNewsletterMessage
from ...models.public_newsletter_subscribe_request import PublicNewsletterSubscribeRequest
from typing import cast


def _get_kwargs(
    *,
    body: PublicNewsletterSubscribeRequest
    | PublicNewsletterSubscribeRequest
    | PublicNewsletterSubscribeRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/public/discover/newsletter-subscribers/subscribe/",
    }

    if isinstance(body, PublicNewsletterSubscribeRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PublicNewsletterSubscribeRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, PublicNewsletterSubscribeRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PublicNewsletterMessage | None:
    if response.status_code == 202:
        response_202 = PublicNewsletterMessage.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PublicNewsletterMessage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PublicNewsletterSubscribeRequest
    | PublicNewsletterSubscribeRequest
    | PublicNewsletterSubscribeRequest
    | Unset = UNSET,
) -> Response[PublicNewsletterMessage]:
    """Request a newsletter subscription (public)

     PUBLIC: Starts a double opt-in subscription. A confirmation email is sent to the address and the
    subscription only becomes active once the link in that email is confirmed. The response is identical
    whether or not the address is already known.

    Args:
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PublicNewsletterMessage]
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
    client: AuthenticatedClient,
    body: PublicNewsletterSubscribeRequest
    | PublicNewsletterSubscribeRequest
    | PublicNewsletterSubscribeRequest
    | Unset = UNSET,
) -> PublicNewsletterMessage | None:
    """Request a newsletter subscription (public)

     PUBLIC: Starts a double opt-in subscription. A confirmation email is sent to the address and the
    subscription only becomes active once the link in that email is confirmed. The response is identical
    whether or not the address is already known.

    Args:
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PublicNewsletterMessage
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PublicNewsletterSubscribeRequest
    | PublicNewsletterSubscribeRequest
    | PublicNewsletterSubscribeRequest
    | Unset = UNSET,
) -> Response[PublicNewsletterMessage]:
    """Request a newsletter subscription (public)

     PUBLIC: Starts a double opt-in subscription. A confirmation email is sent to the address and the
    subscription only becomes active once the link in that email is confirmed. The response is identical
    whether or not the address is already known.

    Args:
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PublicNewsletterMessage]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PublicNewsletterSubscribeRequest
    | PublicNewsletterSubscribeRequest
    | PublicNewsletterSubscribeRequest
    | Unset = UNSET,
) -> PublicNewsletterMessage | None:
    """Request a newsletter subscription (public)

     PUBLIC: Starts a double opt-in subscription. A confirmation email is sent to the address and the
    subscription only becomes active once the link in that email is confirmed. The response is identical
    whether or not the address is already known.

    Args:
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are accepted; nothing else can be set.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PublicNewsletterMessage
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
