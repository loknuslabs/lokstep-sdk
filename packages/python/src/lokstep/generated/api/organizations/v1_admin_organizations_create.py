from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.organization import Organization
from ...models.organization_request import OrganizationRequest
from ...models.paginated_organization_list import PaginatedOrganizationList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: OrganizationRequest | OrganizationRequest | OrganizationRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/organizations/",
        "params": params,
    }

    if isinstance(body, OrganizationRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, OrganizationRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, OrganizationRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Organization | PaginatedOrganizationList | None:
    if response.status_code == 200:
        response_200 = PaginatedOrganizationList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = Organization.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Organization | PaginatedOrganizationList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationRequest | OrganizationRequest | OrganizationRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Organization | PaginatedOrganizationList]:
    """List or create organizations (admin only)

     ADMIN ONLY: List all organizations. Create a new organization by providing a name; slug and owner
    are assigned automatically (owner is the authenticated admin).

    Args:
        page (int | Unset):
        body (OrganizationRequest):
        body (OrganizationRequest):
        body (OrganizationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Organization | PaginatedOrganizationList]
    """

    kwargs = _get_kwargs(
        body=body,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationRequest | OrganizationRequest | OrganizationRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Organization | PaginatedOrganizationList | None:
    """List or create organizations (admin only)

     ADMIN ONLY: List all organizations. Create a new organization by providing a name; slug and owner
    are assigned automatically (owner is the authenticated admin).

    Args:
        page (int | Unset):
        body (OrganizationRequest):
        body (OrganizationRequest):
        body (OrganizationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Organization | PaginatedOrganizationList
    """

    return sync_detailed(
        client=client,
        body=body,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationRequest | OrganizationRequest | OrganizationRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Organization | PaginatedOrganizationList]:
    """List or create organizations (admin only)

     ADMIN ONLY: List all organizations. Create a new organization by providing a name; slug and owner
    are assigned automatically (owner is the authenticated admin).

    Args:
        page (int | Unset):
        body (OrganizationRequest):
        body (OrganizationRequest):
        body (OrganizationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Organization | PaginatedOrganizationList]
    """

    kwargs = _get_kwargs(
        body=body,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationRequest | OrganizationRequest | OrganizationRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Organization | PaginatedOrganizationList | None:
    """List or create organizations (admin only)

     ADMIN ONLY: List all organizations. Create a new organization by providing a name; slug and owner
    are assigned automatically (owner is the authenticated admin).

    Args:
        page (int | Unset):
        body (OrganizationRequest):
        body (OrganizationRequest):
        body (OrganizationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Organization | PaginatedOrganizationList
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            page=page,
        )
    ).parsed
