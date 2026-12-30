from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.terms_status import TermsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    app: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_app: str | Unset = UNSET
    if not isinstance(app, Unset):
        json_app = str(app)
    params["app"] = json_app

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/terms/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> TermsStatus | None:
    if response.status_code == 200:
        response_200 = TermsStatus.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[TermsStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    app: UUID | Unset = UNSET,
) -> Response[TermsStatus]:
    """Show the terms to accept next

     `current` is the next text to accept: LokSTEP's own, then the app's. Ask again after each answer
    until `accepted` is true. Without `app`, the apps are those with a license that waits for you.

    Args:
        app (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TermsStatus]
    """

    kwargs = _get_kwargs(
        app=app,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    app: UUID | Unset = UNSET,
) -> TermsStatus | None:
    """Show the terms to accept next

     `current` is the next text to accept: LokSTEP's own, then the app's. Ask again after each answer
    until `accepted` is true. Without `app`, the apps are those with a license that waits for you.

    Args:
        app (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TermsStatus
    """

    return sync_detailed(
        client=client,
        app=app,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    app: UUID | Unset = UNSET,
) -> Response[TermsStatus]:
    """Show the terms to accept next

     `current` is the next text to accept: LokSTEP's own, then the app's. Ask again after each answer
    until `accepted` is true. Without `app`, the apps are those with a license that waits for you.

    Args:
        app (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TermsStatus]
    """

    kwargs = _get_kwargs(
        app=app,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    app: UUID | Unset = UNSET,
) -> TermsStatus | None:
    """Show the terms to accept next

     `current` is the next text to accept: LokSTEP's own, then the app's. Ask again after each answer
    until `accepted` is true. Without `app`, the apps are those with a license that waits for you.

    Args:
        app (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TermsStatus
    """

    return (
        await asyncio_detailed(
            client=client,
            app=app,
        )
    ).parsed
