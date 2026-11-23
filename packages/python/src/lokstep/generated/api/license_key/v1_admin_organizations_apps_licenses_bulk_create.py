from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.license_bulk_issue_request import LicenseBulkIssueRequest
from ...models.license_bulk_issue_response import LicenseBulkIssueResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    *,
    body: LicenseBulkIssueRequest
    | LicenseBulkIssueRequest
    | LicenseBulkIssueRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/licenses/bulk/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
    }

    if isinstance(body, LicenseBulkIssueRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> LicenseBulkIssueResponse | None:
    if response.status_code == 201:
        response_201 = LicenseBulkIssueResponse.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[LicenseBulkIssueResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: LicenseBulkIssueRequest
    | LicenseBulkIssueRequest
    | LicenseBulkIssueRequest
    | Unset = UNSET,
) -> Response[LicenseBulkIssueResponse]:
    """Bulk issue license keys (admin only)

     ADMIN ONLY: Issue several licenses without a payment for the selected application, either to a list
    of email addresses (`recipients`) or as unassigned keys (`count`). Addresses without an account
    receive an unclaimed key. At most `LICENSE_BULK_MAX` keys per request.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LicenseBulkIssueResponse]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: LicenseBulkIssueRequest
    | LicenseBulkIssueRequest
    | LicenseBulkIssueRequest
    | Unset = UNSET,
) -> LicenseBulkIssueResponse | None:
    """Bulk issue license keys (admin only)

     ADMIN ONLY: Issue several licenses without a payment for the selected application, either to a list
    of email addresses (`recipients`) or as unassigned keys (`count`). Addresses without an account
    receive an unclaimed key. At most `LICENSE_BULK_MAX` keys per request.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LicenseBulkIssueResponse
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: LicenseBulkIssueRequest
    | LicenseBulkIssueRequest
    | LicenseBulkIssueRequest
    | Unset = UNSET,
) -> Response[LicenseBulkIssueResponse]:
    """Bulk issue license keys (admin only)

     ADMIN ONLY: Issue several licenses without a payment for the selected application, either to a list
    of email addresses (`recipients`) or as unassigned keys (`count`). Addresses without an account
    receive an unclaimed key. At most `LICENSE_BULK_MAX` keys per request.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LicenseBulkIssueResponse]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: LicenseBulkIssueRequest
    | LicenseBulkIssueRequest
    | LicenseBulkIssueRequest
    | Unset = UNSET,
) -> LicenseBulkIssueResponse | None:
    """Bulk issue license keys (admin only)

     ADMIN ONLY: Issue several licenses without a payment for the selected application, either to a list
    of email addresses (`recipients`) or as unassigned keys (`count`). Addresses without an account
    receive an unclaimed key. At most `LICENSE_BULK_MAX` keys per request.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.
        body (LicenseBulkIssueRequest | Unset): Issue several complimentary licenses in one
            request, either to listed emails or as unassigned keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LicenseBulkIssueResponse
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
