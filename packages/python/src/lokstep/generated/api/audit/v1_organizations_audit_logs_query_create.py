from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.list_query_request_request import ListQueryRequestRequest
from ...models.paginated_audit_log_list import PaginatedAuditLogList
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    *,
    body: ListQueryRequestRequest
    | ListQueryRequestRequest
    | ListQueryRequestRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/organizations/{organization_id}/audit-logs/query/".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    if isinstance(body, ListQueryRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, ListQueryRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, ListQueryRequestRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedAuditLogList | None:
    if response.status_code == 200:
        response_200 = PaginatedAuditLogList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedAuditLogList]:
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
    body: ListQueryRequestRequest
    | ListQueryRequestRequest
    | ListQueryRequestRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedAuditLogList]:
    """Query audit logs for an organization

     Query list records with optional filters and pagination in the request body. Each filter object has
    `value`, `filter_type` (starts_with, includes, ends_with, equals, greater_than,
    greater_than_or_equal_to, less_than, less_than_or_equal_to), and `properties`. Multiple filters are
    ANDed; multiple properties within one filter are ORed. Allowed properties for this endpoint:
    `action` (string), `created_at` (datetime), `ip_address` (string), `resource_id` (string),
    `resource_type` (string), `user__email` (string). Optional `ordering` is one of `action`,
    `resource_type`, `resource_id`, `user__email`, `ip_address`, `created_at`, with an optional leading
    `-`.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedAuditLogList]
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
    body: ListQueryRequestRequest
    | ListQueryRequestRequest
    | ListQueryRequestRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedAuditLogList | None:
    """Query audit logs for an organization

     Query list records with optional filters and pagination in the request body. Each filter object has
    `value`, `filter_type` (starts_with, includes, ends_with, equals, greater_than,
    greater_than_or_equal_to, less_than, less_than_or_equal_to), and `properties`. Multiple filters are
    ANDed; multiple properties within one filter are ORed. Allowed properties for this endpoint:
    `action` (string), `created_at` (datetime), `ip_address` (string), `resource_id` (string),
    `resource_type` (string), `user__email` (string). Optional `ordering` is one of `action`,
    `resource_type`, `resource_id`, `user__email`, `ip_address`, `created_at`, with an optional leading
    `-`.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedAuditLogList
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
    body: ListQueryRequestRequest
    | ListQueryRequestRequest
    | ListQueryRequestRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedAuditLogList]:
    """Query audit logs for an organization

     Query list records with optional filters and pagination in the request body. Each filter object has
    `value`, `filter_type` (starts_with, includes, ends_with, equals, greater_than,
    greater_than_or_equal_to, less_than, less_than_or_equal_to), and `properties`. Multiple filters are
    ANDed; multiple properties within one filter are ORed. Allowed properties for this endpoint:
    `action` (string), `created_at` (datetime), `ip_address` (string), `resource_id` (string),
    `resource_type` (string), `user__email` (string). Optional `ordering` is one of `action`,
    `resource_type`, `resource_id`, `user__email`, `ip_address`, `created_at`, with an optional leading
    `-`.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedAuditLogList]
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
    body: ListQueryRequestRequest
    | ListQueryRequestRequest
    | ListQueryRequestRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedAuditLogList | None:
    """Query audit logs for an organization

     Query list records with optional filters and pagination in the request body. Each filter object has
    `value`, `filter_type` (starts_with, includes, ends_with, equals, greater_than,
    greater_than_or_equal_to, less_than, less_than_or_equal_to), and `properties`. Multiple filters are
    ANDed; multiple properties within one filter are ORed. Allowed properties for this endpoint:
    `action` (string), `created_at` (datetime), `ip_address` (string), `resource_id` (string),
    `resource_type` (string), `user__email` (string). Optional `ordering` is one of `action`,
    `resource_type`, `resource_id`, `user__email`, `ip_address`, `created_at`, with an optional leading
    `-`.

    Args:
        organization_id (UUID):
        page (int | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedAuditLogList
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            client=client,
            body=body,
            page=page,
        )
    ).parsed
