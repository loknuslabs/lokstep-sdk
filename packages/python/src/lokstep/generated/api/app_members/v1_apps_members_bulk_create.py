from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.app_member_accepted import AppMemberAccepted
from ...models.app_member_bulk_create_request import AppMemberBulkCreateRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: UUID,
    *,
    body: AppMemberBulkCreateRequest
    | AppMemberBulkCreateRequest
    | AppMemberBulkCreateRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/apps/{app_id}/members/bulk/".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    if isinstance(body, AppMemberBulkCreateRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AppMemberAccepted | None:
    if response.status_code == 202:
        response_202 = AppMemberAccepted.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AppMemberAccepted]:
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
    body: AppMemberBulkCreateRequest
    | AppMemberBulkCreateRequest
    | AppMemberBulkCreateRequest
    | Unset = UNSET,
) -> Response[AppMemberAccepted]:
    """Add several application members

     Invite up to 50 emails to one role. The response is the same whichever addresses have accounts.
    Allowed for app admins, organization owners and admins, and staff.

    Args:
        app_id (UUID):
        body (AppMemberBulkCreateRequest):
        body (AppMemberBulkCreateRequest):
        body (AppMemberBulkCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppMemberAccepted]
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
    body: AppMemberBulkCreateRequest
    | AppMemberBulkCreateRequest
    | AppMemberBulkCreateRequest
    | Unset = UNSET,
) -> AppMemberAccepted | None:
    """Add several application members

     Invite up to 50 emails to one role. The response is the same whichever addresses have accounts.
    Allowed for app admins, organization owners and admins, and staff.

    Args:
        app_id (UUID):
        body (AppMemberBulkCreateRequest):
        body (AppMemberBulkCreateRequest):
        body (AppMemberBulkCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppMemberAccepted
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
    body: AppMemberBulkCreateRequest
    | AppMemberBulkCreateRequest
    | AppMemberBulkCreateRequest
    | Unset = UNSET,
) -> Response[AppMemberAccepted]:
    """Add several application members

     Invite up to 50 emails to one role. The response is the same whichever addresses have accounts.
    Allowed for app admins, organization owners and admins, and staff.

    Args:
        app_id (UUID):
        body (AppMemberBulkCreateRequest):
        body (AppMemberBulkCreateRequest):
        body (AppMemberBulkCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppMemberAccepted]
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
    body: AppMemberBulkCreateRequest
    | AppMemberBulkCreateRequest
    | AppMemberBulkCreateRequest
    | Unset = UNSET,
) -> AppMemberAccepted | None:
    """Add several application members

     Invite up to 50 emails to one role. The response is the same whichever addresses have accounts.
    Allowed for app admins, organization owners and admins, and staff.

    Args:
        app_id (UUID):
        body (AppMemberBulkCreateRequest):
        body (AppMemberBulkCreateRequest):
        body (AppMemberBulkCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppMemberAccepted
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
