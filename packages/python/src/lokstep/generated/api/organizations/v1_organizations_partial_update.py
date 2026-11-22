from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.organization import Organization
from ...models.patched_organization_request import PatchedOrganizationRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    body: PatchedOrganizationRequest
    | PatchedOrganizationRequest
    | PatchedOrganizationRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/organizations/{id}/".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, PatchedOrganizationRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PatchedOrganizationRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, PatchedOrganizationRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Organization | None:
    if response.status_code == 200:
        response_200 = Organization.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Organization]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedOrganizationRequest
    | PatchedOrganizationRequest
    | PatchedOrganizationRequest
    | Unset = UNSET,
) -> Response[Organization]:
    """Retrieve, update, or delete an organization (non-admin)

     NON-ADMIN: Retrieve an organization where you have membership or ownership. Update or delete
    requires owner/admin access.

    Args:
        id (UUID):
        body (PatchedOrganizationRequest | Unset):
        body (PatchedOrganizationRequest | Unset):
        body (PatchedOrganizationRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Organization]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedOrganizationRequest
    | PatchedOrganizationRequest
    | PatchedOrganizationRequest
    | Unset = UNSET,
) -> Organization | None:
    """Retrieve, update, or delete an organization (non-admin)

     NON-ADMIN: Retrieve an organization where you have membership or ownership. Update or delete
    requires owner/admin access.

    Args:
        id (UUID):
        body (PatchedOrganizationRequest | Unset):
        body (PatchedOrganizationRequest | Unset):
        body (PatchedOrganizationRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Organization
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedOrganizationRequest
    | PatchedOrganizationRequest
    | PatchedOrganizationRequest
    | Unset = UNSET,
) -> Response[Organization]:
    """Retrieve, update, or delete an organization (non-admin)

     NON-ADMIN: Retrieve an organization where you have membership or ownership. Update or delete
    requires owner/admin access.

    Args:
        id (UUID):
        body (PatchedOrganizationRequest | Unset):
        body (PatchedOrganizationRequest | Unset):
        body (PatchedOrganizationRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Organization]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedOrganizationRequest
    | PatchedOrganizationRequest
    | PatchedOrganizationRequest
    | Unset = UNSET,
) -> Organization | None:
    """Retrieve, update, or delete an organization (non-admin)

     NON-ADMIN: Retrieve an organization where you have membership or ownership. Update or delete
    requires owner/admin access.

    Args:
        id (UUID):
        body (PatchedOrganizationRequest | Unset):
        body (PatchedOrganizationRequest | Unset):
        body (PatchedOrganizationRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Organization
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
