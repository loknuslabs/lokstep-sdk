from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account import Account
from ...models.patched_account_request import PatchedAccountRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PatchedAccountRequest | PatchedAccountRequest | PatchedAccountRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/user/modify/",
    }

    if isinstance(body, PatchedAccountRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Account | None:
    if response.status_code == 200:
        response_200 = Account.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Account]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PatchedAccountRequest | PatchedAccountRequest | PatchedAccountRequest | Unset = UNSET,
) -> Response[Account]:
    """Modify user

     Modify your own information. The address is changed with `POST /api/v1/user/email/change/`.

    Args:
        body (PatchedAccountRequest | Unset): The signed-in person's own account.
        body (PatchedAccountRequest | Unset): The signed-in person's own account.
        body (PatchedAccountRequest | Unset): The signed-in person's own account.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Account]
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
    body: PatchedAccountRequest | PatchedAccountRequest | PatchedAccountRequest | Unset = UNSET,
) -> Account | None:
    """Modify user

     Modify your own information. The address is changed with `POST /api/v1/user/email/change/`.

    Args:
        body (PatchedAccountRequest | Unset): The signed-in person's own account.
        body (PatchedAccountRequest | Unset): The signed-in person's own account.
        body (PatchedAccountRequest | Unset): The signed-in person's own account.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Account
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PatchedAccountRequest | PatchedAccountRequest | PatchedAccountRequest | Unset = UNSET,
) -> Response[Account]:
    """Modify user

     Modify your own information. The address is changed with `POST /api/v1/user/email/change/`.

    Args:
        body (PatchedAccountRequest | Unset): The signed-in person's own account.
        body (PatchedAccountRequest | Unset): The signed-in person's own account.
        body (PatchedAccountRequest | Unset): The signed-in person's own account.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Account]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PatchedAccountRequest | PatchedAccountRequest | PatchedAccountRequest | Unset = UNSET,
) -> Account | None:
    """Modify user

     Modify your own information. The address is changed with `POST /api/v1/user/email/change/`.

    Args:
        body (PatchedAccountRequest | Unset): The signed-in person's own account.
        body (PatchedAccountRequest | Unset): The signed-in person's own account.
        body (PatchedAccountRequest | Unset): The signed-in person's own account.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Account
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
