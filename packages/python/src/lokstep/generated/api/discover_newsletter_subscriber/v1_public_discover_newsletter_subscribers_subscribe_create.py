from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.public_newsletter_message import PublicNewsletterMessage
from ...models.public_newsletter_subscribe_request import PublicNewsletterSubscribeRequest
from ...types import UNSET, Response, Unset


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

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | PublicNewsletterMessage | None:
    if response.status_code == 202:
        response_202 = PublicNewsletterMessage.from_dict(response.json())

        return response_202

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | PublicNewsletterMessage]:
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
) -> Response[Any | PublicNewsletterMessage]:
    """Request a newsletter subscription (public)

     PUBLIC: Starts a double opt-in subscription. A confirmation email is sent to the address and the
    subscription only becomes active once the link in that email is confirmed. The response is identical
    whether or not the address is already known. Some apps also need a Cloudflare Turnstile token, given
    for the action `newsletter`.

    Args:
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PublicNewsletterMessage]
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
) -> Any | PublicNewsletterMessage | None:
    """Request a newsletter subscription (public)

     PUBLIC: Starts a double opt-in subscription. A confirmation email is sent to the address and the
    subscription only becomes active once the link in that email is confirmed. The response is identical
    whether or not the address is already known. Some apps also need a Cloudflare Turnstile token, given
    for the action `newsletter`.

    Args:
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PublicNewsletterMessage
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
) -> Response[Any | PublicNewsletterMessage]:
    """Request a newsletter subscription (public)

     PUBLIC: Starts a double opt-in subscription. A confirmation email is sent to the address and the
    subscription only becomes active once the link in that email is confirmed. The response is identical
    whether or not the address is already known. Some apps also need a Cloudflare Turnstile token, given
    for the action `newsletter`.

    Args:
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PublicNewsletterMessage]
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
) -> Any | PublicNewsletterMessage | None:
    """Request a newsletter subscription (public)

     PUBLIC: Starts a double opt-in subscription. A confirmation email is sent to the address and the
    subscription only becomes active once the link in that email is confirmed. The response is identical
    whether or not the address is already known. Some apps also need a Cloudflare Turnstile token, given
    for the action `newsletter`.

    Args:
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.
        body (PublicNewsletterSubscribeRequest): Anonymous subscribe request. Only the app and the
            address are kept; nothing else can be set.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PublicNewsletterMessage
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
