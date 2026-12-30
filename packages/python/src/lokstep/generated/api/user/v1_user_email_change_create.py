from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.email_change_accepted import EmailChangeAccepted
from ...models.email_change_request import EmailChangeRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: EmailChangeRequest | EmailChangeRequest | EmailChangeRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/user/email/change/",
    }

    if isinstance(body, EmailChangeRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | EmailChangeAccepted | None:
    if response.status_code == 202:
        response_202 = EmailChangeAccepted.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | EmailChangeAccepted]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: EmailChangeRequest | EmailChangeRequest | EmailChangeRequest | Unset = UNSET,
) -> Response[Any | EmailChangeAccepted]:
    """Ask to change your email address

     Email a link to the new address. The current one stays, also for signing in, until the link is
    opened while signed in to this account (`POST /api/v1/user/email/verify/confirm/`). Confirm your
    identity first with `POST /api/auth/confirm`; each check covers one request. The answer is the same
    when another account already uses the address. The current address gets a notice. Sending the
    current address cancels a waiting change.

    Args:
        body (EmailChangeRequest):
        body (EmailChangeRequest):
        body (EmailChangeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EmailChangeAccepted]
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
    body: EmailChangeRequest | EmailChangeRequest | EmailChangeRequest | Unset = UNSET,
) -> Any | EmailChangeAccepted | None:
    """Ask to change your email address

     Email a link to the new address. The current one stays, also for signing in, until the link is
    opened while signed in to this account (`POST /api/v1/user/email/verify/confirm/`). Confirm your
    identity first with `POST /api/auth/confirm`; each check covers one request. The answer is the same
    when another account already uses the address. The current address gets a notice. Sending the
    current address cancels a waiting change.

    Args:
        body (EmailChangeRequest):
        body (EmailChangeRequest):
        body (EmailChangeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EmailChangeAccepted
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: EmailChangeRequest | EmailChangeRequest | EmailChangeRequest | Unset = UNSET,
) -> Response[Any | EmailChangeAccepted]:
    """Ask to change your email address

     Email a link to the new address. The current one stays, also for signing in, until the link is
    opened while signed in to this account (`POST /api/v1/user/email/verify/confirm/`). Confirm your
    identity first with `POST /api/auth/confirm`; each check covers one request. The answer is the same
    when another account already uses the address. The current address gets a notice. Sending the
    current address cancels a waiting change.

    Args:
        body (EmailChangeRequest):
        body (EmailChangeRequest):
        body (EmailChangeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EmailChangeAccepted]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: EmailChangeRequest | EmailChangeRequest | EmailChangeRequest | Unset = UNSET,
) -> Any | EmailChangeAccepted | None:
    """Ask to change your email address

     Email a link to the new address. The current one stays, also for signing in, until the link is
    opened while signed in to this account (`POST /api/v1/user/email/verify/confirm/`). Confirm your
    identity first with `POST /api/auth/confirm`; each check covers one request. The answer is the same
    when another account already uses the address. The current address gets a notice. Sending the
    current address cancels a waiting change.

    Args:
        body (EmailChangeRequest):
        body (EmailChangeRequest):
        body (EmailChangeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EmailChangeAccepted
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
