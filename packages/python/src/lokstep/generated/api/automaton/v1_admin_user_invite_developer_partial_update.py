from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.patched_user_serializer_admin_request import PatchedUserSerializerAdminRequest
from ...models.user_serializer_admin import UserSerializerAdmin
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: PatchedUserSerializerAdminRequest
    | PatchedUserSerializerAdminRequest
    | PatchedUserSerializerAdminRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/admin/user/invite/developer/",
    }

    if isinstance(body, PatchedUserSerializerAdminRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PatchedUserSerializerAdminRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, PatchedUserSerializerAdminRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> UserSerializerAdmin | None:
    if response.status_code == 200:
        response_200 = UserSerializerAdmin.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[UserSerializerAdmin]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PatchedUserSerializerAdminRequest
    | PatchedUserSerializerAdminRequest
    | PatchedUserSerializerAdminRequest
    | Unset = UNSET,
) -> Response[UserSerializerAdmin]:
    """Invite User To Developer Group

     Invite User to Developer Group, as well as send them a link to the Discord channel

    Args:
        body (PatchedUserSerializerAdminRequest | Unset):
        body (PatchedUserSerializerAdminRequest | Unset):
        body (PatchedUserSerializerAdminRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UserSerializerAdmin]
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
    body: PatchedUserSerializerAdminRequest
    | PatchedUserSerializerAdminRequest
    | PatchedUserSerializerAdminRequest
    | Unset = UNSET,
) -> UserSerializerAdmin | None:
    """Invite User To Developer Group

     Invite User to Developer Group, as well as send them a link to the Discord channel

    Args:
        body (PatchedUserSerializerAdminRequest | Unset):
        body (PatchedUserSerializerAdminRequest | Unset):
        body (PatchedUserSerializerAdminRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UserSerializerAdmin
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PatchedUserSerializerAdminRequest
    | PatchedUserSerializerAdminRequest
    | PatchedUserSerializerAdminRequest
    | Unset = UNSET,
) -> Response[UserSerializerAdmin]:
    """Invite User To Developer Group

     Invite User to Developer Group, as well as send them a link to the Discord channel

    Args:
        body (PatchedUserSerializerAdminRequest | Unset):
        body (PatchedUserSerializerAdminRequest | Unset):
        body (PatchedUserSerializerAdminRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UserSerializerAdmin]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PatchedUserSerializerAdminRequest
    | PatchedUserSerializerAdminRequest
    | PatchedUserSerializerAdminRequest
    | Unset = UNSET,
) -> UserSerializerAdmin | None:
    """Invite User To Developer Group

     Invite User to Developer Group, as well as send them a link to the Discord channel

    Args:
        body (PatchedUserSerializerAdminRequest | Unset):
        body (PatchedUserSerializerAdminRequest | Unset):
        body (PatchedUserSerializerAdminRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UserSerializerAdmin
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
