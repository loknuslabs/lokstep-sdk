from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.organization_module import OrganizationModule
from ...models.organization_module_request import OrganizationModuleRequest
from ...models.paginated_organization_module_list import PaginatedOrganizationModuleList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: OrganizationModuleRequest
    | OrganizationModuleRequest
    | OrganizationModuleRequest
    | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["organization"] = organization

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/organization-modules/",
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
) -> OrganizationModule | PaginatedOrganizationModuleList | None:
    if response.status_code == 200:
        response_200 = PaginatedOrganizationModuleList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = OrganizationModule.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[OrganizationModule | PaginatedOrganizationModuleList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationModuleRequest
    | OrganizationModuleRequest
    | OrganizationModuleRequest
    | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[OrganizationModule | PaginatedOrganizationModuleList]:
    """List or create organization module assignments (non-admin)

     NON-ADMIN: List organization module assignments where you have owner/admin membership. Enabling a
    module is restricted to platform staff.

    Args:
        organization (str | Unset):
        page (int | Unset):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationModule | PaginatedOrganizationModuleList]
    """

    kwargs = _get_kwargs(
        body=body,
        organization=organization,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationModuleRequest
    | OrganizationModuleRequest
    | OrganizationModuleRequest
    | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> OrganizationModule | PaginatedOrganizationModuleList | None:
    """List or create organization module assignments (non-admin)

     NON-ADMIN: List organization module assignments where you have owner/admin membership. Enabling a
    module is restricted to platform staff.

    Args:
        organization (str | Unset):
        page (int | Unset):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationModule | PaginatedOrganizationModuleList
    """

    return sync_detailed(
        client=client,
        body=body,
        organization=organization,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationModuleRequest
    | OrganizationModuleRequest
    | OrganizationModuleRequest
    | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[OrganizationModule | PaginatedOrganizationModuleList]:
    """List or create organization module assignments (non-admin)

     NON-ADMIN: List organization module assignments where you have owner/admin membership. Enabling a
    module is restricted to platform staff.

    Args:
        organization (str | Unset):
        page (int | Unset):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationModule | PaginatedOrganizationModuleList]
    """

    kwargs = _get_kwargs(
        body=body,
        organization=organization,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: OrganizationModuleRequest
    | OrganizationModuleRequest
    | OrganizationModuleRequest
    | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> OrganizationModule | PaginatedOrganizationModuleList | None:
    """List or create organization module assignments (non-admin)

     NON-ADMIN: List organization module assignments where you have owner/admin membership. Enabling a
    module is restricted to platform staff.

    Args:
        organization (str | Unset):
        page (int | Unset):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):
        body (OrganizationModuleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationModule | PaginatedOrganizationModuleList
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            organization=organization,
            page=page,
        )
    ).parsed
