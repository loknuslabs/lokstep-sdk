from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stripe_account import StripeAccount
from ...types import UNSET, Response


def _get_kwargs(
    *,
    code: str,
    state: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["code"] = code

    params["state"] = state

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/stripe/connect/callback/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> StripeAccount | None:
    if response.status_code == 200:
        response_200 = StripeAccount.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[StripeAccount]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    code: str,
    state: str,
) -> Response[StripeAccount]:
    """Stripe Connect OAuth callback (non-admin)

     NON-ADMIN: Exchange OAuth code for a connected account. The console calls it, signed in as the
    person who started, with the `code` and `state` that Stripe added to its page. A `state` works once,
    for 10 minutes. `organization` in the answer is the organization's id.

    Args:
        code (str):
        state (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StripeAccount]
    """

    kwargs = _get_kwargs(
        code=code,
        state=state,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    code: str,
    state: str,
) -> StripeAccount | None:
    """Stripe Connect OAuth callback (non-admin)

     NON-ADMIN: Exchange OAuth code for a connected account. The console calls it, signed in as the
    person who started, with the `code` and `state` that Stripe added to its page. A `state` works once,
    for 10 minutes. `organization` in the answer is the organization's id.

    Args:
        code (str):
        state (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StripeAccount
    """

    return sync_detailed(
        client=client,
        code=code,
        state=state,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    code: str,
    state: str,
) -> Response[StripeAccount]:
    """Stripe Connect OAuth callback (non-admin)

     NON-ADMIN: Exchange OAuth code for a connected account. The console calls it, signed in as the
    person who started, with the `code` and `state` that Stripe added to its page. A `state` works once,
    for 10 minutes. `organization` in the answer is the organization's id.

    Args:
        code (str):
        state (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StripeAccount]
    """

    kwargs = _get_kwargs(
        code=code,
        state=state,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    code: str,
    state: str,
) -> StripeAccount | None:
    """Stripe Connect OAuth callback (non-admin)

     NON-ADMIN: Exchange OAuth code for a connected account. The console calls it, signed in as the
    person who started, with the `code` and `state` that Stripe added to its page. A `state` works once,
    for 10 minutes. `organization` in the answer is the organization's id.

    Args:
        code (str):
        state (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StripeAccount
    """

    return (
        await asyncio_detailed(
            client=client,
            code=code,
            state=state,
        )
    ).parsed
