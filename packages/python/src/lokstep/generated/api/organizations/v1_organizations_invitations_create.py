from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.app_member_accepted import AppMemberAccepted
from ...models.organization_invitation_create_request import OrganizationInvitationCreateRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: UUID,
    *,
    body: OrganizationInvitationCreateRequest
    | OrganizationInvitationCreateRequest
    | OrganizationInvitationCreateRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/organizations/{organization_id}/invitations/".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
    }

    if isinstance(body, OrganizationInvitationCreateRequest):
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
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationInvitationCreateRequest
    | OrganizationInvitationCreateRequest
    | OrganizationInvitationCreateRequest
    | Unset = UNSET,
) -> Response[AppMemberAccepted]:
    """Invite someone to the organization

     Invite someone by email address. They join after they accept, signed in to an account that confirmed
    this address. The answer never says whether the address has an account. Organization owners, admins
    and staff only; only the owner can invite another owner.

    Args:
        organization_id (UUID):
        body (OrganizationInvitationCreateRequest):
        body (OrganizationInvitationCreateRequest):
        body (OrganizationInvitationCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppMemberAccepted]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationInvitationCreateRequest
    | OrganizationInvitationCreateRequest
    | OrganizationInvitationCreateRequest
    | Unset = UNSET,
) -> AppMemberAccepted | None:
    """Invite someone to the organization

     Invite someone by email address. They join after they accept, signed in to an account that confirmed
    this address. The answer never says whether the address has an account. Organization owners, admins
    and staff only; only the owner can invite another owner.

    Args:
        organization_id (UUID):
        body (OrganizationInvitationCreateRequest):
        body (OrganizationInvitationCreateRequest):
        body (OrganizationInvitationCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppMemberAccepted
    """

    return sync_detailed(
        organization_id=organization_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationInvitationCreateRequest
    | OrganizationInvitationCreateRequest
    | OrganizationInvitationCreateRequest
    | Unset = UNSET,
) -> Response[AppMemberAccepted]:
    """Invite someone to the organization

     Invite someone by email address. They join after they accept, signed in to an account that confirmed
    this address. The answer never says whether the address has an account. Organization owners, admins
    and staff only; only the owner can invite another owner.

    Args:
        organization_id (UUID):
        body (OrganizationInvitationCreateRequest):
        body (OrganizationInvitationCreateRequest):
        body (OrganizationInvitationCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppMemberAccepted]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationInvitationCreateRequest
    | OrganizationInvitationCreateRequest
    | OrganizationInvitationCreateRequest
    | Unset = UNSET,
) -> AppMemberAccepted | None:
    """Invite someone to the organization

     Invite someone by email address. They join after they accept, signed in to an account that confirmed
    this address. The answer never says whether the address has an account. Organization owners, admins
    and staff only; only the owner can invite another owner.

    Args:
        organization_id (UUID):
        body (OrganizationInvitationCreateRequest):
        body (OrganizationInvitationCreateRequest):
        body (OrganizationInvitationCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppMemberAccepted
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            client=client,
            body=body,
        )
    ).parsed
