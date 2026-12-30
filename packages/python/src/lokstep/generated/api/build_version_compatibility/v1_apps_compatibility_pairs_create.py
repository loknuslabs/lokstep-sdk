from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.compatibility_pair import CompatibilityPair
from ...models.compatibility_pair_request import CompatibilityPairRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: UUID,
    *,
    body: CompatibilityPairRequest
    | CompatibilityPairRequest
    | CompatibilityPairRequest
    | Unset = UNSET,
    client_version: str | Unset = UNSET,
    page: int | Unset = UNSET,
    server_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["client_version"] = client_version

    params["page"] = page

    params["server_version"] = server_version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/apps/{app_id}/compatibility-pairs/".format(
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    if isinstance(body, CompatibilityPairRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CompatibilityPair | None:
    if response.status_code == 201:
        response_201 = CompatibilityPair.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient | Client,
    body: CompatibilityPairRequest
    | CompatibilityPairRequest
    | CompatibilityPairRequest
    | Unset = UNSET,
    client_version: str | Unset = UNSET,
    page: int | Unset = UNSET,
    server_version: str | Unset = UNSET,
) -> Response[CompatibilityPair]:
    """List or create compatibility pairs of an app

     Server and client versions of the app that work together. Owners, admins and developers see and
    create all of them. Everyone else with a role on the app sees the pairs of builds that they can see.

    Args:
        app_id (UUID):
        client_version (str | Unset):
        page (int | Unset):
        server_version (str | Unset):
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompatibilityPair]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        body=body,
        client_version=client_version,
        page=page,
        server_version=server_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CompatibilityPairRequest
    | CompatibilityPairRequest
    | CompatibilityPairRequest
    | Unset = UNSET,
    client_version: str | Unset = UNSET,
    page: int | Unset = UNSET,
    server_version: str | Unset = UNSET,
) -> CompatibilityPair | None:
    """List or create compatibility pairs of an app

     Server and client versions of the app that work together. Owners, admins and developers see and
    create all of them. Everyone else with a role on the app sees the pairs of builds that they can see.

    Args:
        app_id (UUID):
        client_version (str | Unset):
        page (int | Unset):
        server_version (str | Unset):
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompatibilityPair
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
        body=body,
        client_version=client_version,
        page=page,
        server_version=server_version,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CompatibilityPairRequest
    | CompatibilityPairRequest
    | CompatibilityPairRequest
    | Unset = UNSET,
    client_version: str | Unset = UNSET,
    page: int | Unset = UNSET,
    server_version: str | Unset = UNSET,
) -> Response[CompatibilityPair]:
    """List or create compatibility pairs of an app

     Server and client versions of the app that work together. Owners, admins and developers see and
    create all of them. Everyone else with a role on the app sees the pairs of builds that they can see.

    Args:
        app_id (UUID):
        client_version (str | Unset):
        page (int | Unset):
        server_version (str | Unset):
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompatibilityPair]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        body=body,
        client_version=client_version,
        page=page,
        server_version=server_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CompatibilityPairRequest
    | CompatibilityPairRequest
    | CompatibilityPairRequest
    | Unset = UNSET,
    client_version: str | Unset = UNSET,
    page: int | Unset = UNSET,
    server_version: str | Unset = UNSET,
) -> CompatibilityPair | None:
    """List or create compatibility pairs of an app

     Server and client versions of the app that work together. Owners, admins and developers see and
    create all of them. Everyone else with a role on the app sees the pairs of builds that they can see.

    Args:
        app_id (UUID):
        client_version (str | Unset):
        page (int | Unset):
        server_version (str | Unset):
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.
        body (CompatibilityPairRequest): The same with its id. Apart, because released SDKs refuse
            fields they don't know.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompatibilityPair
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            body=body,
            client_version=client_version,
            page=page,
            server_version=server_version,
        )
    ).parsed
