from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.organization_module_request import OrganizationModuleRequest
from ...models.paginated_organization_module_list import PaginatedOrganizationModuleList
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    *,
    body: OrganizationModuleRequest
    | OrganizationModuleRequest
    | OrganizationModuleRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/organizations/{organization_id}/organization-modules/".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    if isinstance(body, OrganizationModuleRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, OrganizationModuleRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, OrganizationModuleRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedOrganizationModuleList | None:
    if response.status_code == 200:
        response_200 = PaginatedOrganizationModuleList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedOrganizationModuleList]:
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
    body: OrganizationModuleRequest
    | OrganizationModuleRequest
    | OrganizationModuleRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedOrganizationModuleList]:
    """List or create organization module assignments (admin only)

     ADMIN ONLY: List or create organization module records for the selected organization.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedOrganizationModuleList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        body=body,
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
    body: OrganizationModuleRequest
    | OrganizationModuleRequest
    | OrganizationModuleRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedOrganizationModuleList | None:
    """List or create organization module assignments (admin only)

     ADMIN ONLY: List or create organization module records for the selected organization.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedOrganizationModuleList
    """

    return sync_detailed(
        organization_id=organization_id,
        client=client,
        body=body,
        page=page,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationModuleRequest
    | OrganizationModuleRequest
    | OrganizationModuleRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedOrganizationModuleList]:
    """List or create organization module assignments (admin only)

     ADMIN ONLY: List or create organization module records for the selected organization.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedOrganizationModuleList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        body=body,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationModuleRequest
    | OrganizationModuleRequest
    | OrganizationModuleRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedOrganizationModuleList | None:
    """List or create organization module assignments (admin only)

     ADMIN ONLY: List or create organization module records for the selected organization.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedOrganizationModuleList
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            client=client,
            body=body,
            page=page,
        )
    ).parsed
