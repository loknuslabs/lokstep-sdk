from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.compatibility_pair import CompatibilityPair
from ...models.patched_compatibility_pair_request import PatchedCompatibilityPairRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: UUID,
    id: int,
    *,
    body: PatchedCompatibilityPairRequest
    | PatchedCompatibilityPairRequest
    | PatchedCompatibilityPairRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/apps/{app_id}/compatibility-pairs/{id}/".format(
            app_id=quote(str(app_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, PatchedCompatibilityPairRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CompatibilityPair | None:
    if response.status_code == 200:
        response_200 = CompatibilityPair.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CompatibilityPair]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedCompatibilityPairRequest
    | PatchedCompatibilityPairRequest
    | PatchedCompatibilityPairRequest
    | Unset = UNSET,
) -> Response[CompatibilityPair]:
    """Retrieve, change or delete a compatibility pair

     Changing and deleting is for owners, admins and developers of the app.

    Args:
        app_id (UUID):
        id (int):
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompatibilityPair]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedCompatibilityPairRequest
    | PatchedCompatibilityPairRequest
    | PatchedCompatibilityPairRequest
    | Unset = UNSET,
) -> CompatibilityPair | None:
    """Retrieve, change or delete a compatibility pair

     Changing and deleting is for owners, admins and developers of the app.

    Args:
        app_id (UUID):
        id (int):
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompatibilityPair
    """

    return sync_detailed(
        app_id=app_id,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedCompatibilityPairRequest
    | PatchedCompatibilityPairRequest
    | PatchedCompatibilityPairRequest
    | Unset = UNSET,
) -> Response[CompatibilityPair]:
    """Retrieve, change or delete a compatibility pair

     Changing and deleting is for owners, admins and developers of the app.

    Args:
        app_id (UUID):
        id (int):
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompatibilityPair]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedCompatibilityPairRequest
    | PatchedCompatibilityPairRequest
    | PatchedCompatibilityPairRequest
    | Unset = UNSET,
) -> CompatibilityPair | None:
    """Retrieve, change or delete a compatibility pair

     Changing and deleting is for owners, admins and developers of the app.

    Args:
        app_id (UUID):
        id (int):
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.
        body (PatchedCompatibilityPairRequest | Unset): The same with its id. Apart, because
            released SDKs refuse fields they don't know.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompatibilityPair
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
