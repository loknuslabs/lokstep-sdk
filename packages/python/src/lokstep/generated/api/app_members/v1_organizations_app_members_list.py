from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_app_member_list import PaginatedAppMemberList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: UUID,
    *,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/organizations/{organization_id}/app-members/".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedAppMemberList | None:
    if response.status_code == 200:
        response_200 = PaginatedAppMemberList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedAppMemberList]:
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
    page: int | Unset = UNSET,
) -> Response[PaginatedAppMemberList]:
    """List application roles across an organization

     Every application member of every application in the organization, so an administrator can see one
    user's roles in one place. Changes are made on the application member endpoints. Organization
    owners, admins and staff only.

    Args:
        organization_id (UUID):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedAppMemberList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> PaginatedAppMemberList | None:
    """List application roles across an organization

     Every application member of every application in the organization, so an administrator can see one
    user's roles in one place. Changes are made on the application member endpoints. Organization
    owners, admins and staff only.

    Args:
        organization_id (UUID):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedAppMemberList
    """

    return sync_detailed(
        organization_id=organization_id,
        client=client,
        page=page,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> Response[PaginatedAppMemberList]:
    """List application roles across an organization

     Every application member of every application in the organization, so an administrator can see one
    user's roles in one place. Changes are made on the application member endpoints. Organization
    owners, admins and staff only.

    Args:
        organization_id (UUID):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedAppMemberList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> PaginatedAppMemberList | None:
    """List application roles across an organization

     Every application member of every application in the organization, so an administrator can see one
    user's roles in one place. Changes are made on the application member endpoints. Organization
    owners, admins and staff only.

    Args:
        organization_id (UUID):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedAppMemberList
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            client=client,
            page=page,
        )
    ).parsed
