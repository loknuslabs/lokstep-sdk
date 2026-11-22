from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.list_query_request_request import ListQueryRequestRequest
from ...models.paginated_subscription_plan_list import PaginatedSubscriptionPlanList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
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
        "url": "/api/v1/admin/subscription-plans/query/",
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
) -> PaginatedSubscriptionPlanList | None:
    if response.status_code == 200:
        response_200 = PaginatedSubscriptionPlanList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedSubscriptionPlanList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ListQueryRequestRequest
    | ListQueryRequestRequest
    | ListQueryRequestRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedSubscriptionPlanList]:
    """Query subscription plans (admin only)

     Query list records with optional filters and pagination in the request body. Each filter object has
    `value`, `filter_type` (starts_with, includes, ends_with, equals, greater_than,
    greater_than_or_equal_to, less_than, less_than_or_equal_to), and `properties`. Multiple filters are
    ANDed; multiple properties within one filter are ORed. Allowed properties for this endpoint:
    `created_at` (datetime), `is_active` (boolean), `monthly_price` (double), `name` (string), `scope`
    (string), `slug` (string), `updated_at` (datetime), `yearly_price` (double). Optional `ordering` is
    one of `scope`, `name`, `slug`, `monthly_price`, `yearly_price`, `is_active`, `created_at`,
    `updated_at`, with an optional leading `-`.

    Args:
        page (int | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedSubscriptionPlanList]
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
    body: ListQueryRequestRequest
    | ListQueryRequestRequest
    | ListQueryRequestRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedSubscriptionPlanList | None:
    """Query subscription plans (admin only)

     Query list records with optional filters and pagination in the request body. Each filter object has
    `value`, `filter_type` (starts_with, includes, ends_with, equals, greater_than,
    greater_than_or_equal_to, less_than, less_than_or_equal_to), and `properties`. Multiple filters are
    ANDed; multiple properties within one filter are ORed. Allowed properties for this endpoint:
    `created_at` (datetime), `is_active` (boolean), `monthly_price` (double), `name` (string), `scope`
    (string), `slug` (string), `updated_at` (datetime), `yearly_price` (double). Optional `ordering` is
    one of `scope`, `name`, `slug`, `monthly_price`, `yearly_price`, `is_active`, `created_at`,
    `updated_at`, with an optional leading `-`.

    Args:
        page (int | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedSubscriptionPlanList
    """

    return sync_detailed(
        client=client,
        body=body,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ListQueryRequestRequest
    | ListQueryRequestRequest
    | ListQueryRequestRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedSubscriptionPlanList]:
    """Query subscription plans (admin only)

     Query list records with optional filters and pagination in the request body. Each filter object has
    `value`, `filter_type` (starts_with, includes, ends_with, equals, greater_than,
    greater_than_or_equal_to, less_than, less_than_or_equal_to), and `properties`. Multiple filters are
    ANDed; multiple properties within one filter are ORed. Allowed properties for this endpoint:
    `created_at` (datetime), `is_active` (boolean), `monthly_price` (double), `name` (string), `scope`
    (string), `slug` (string), `updated_at` (datetime), `yearly_price` (double). Optional `ordering` is
    one of `scope`, `name`, `slug`, `monthly_price`, `yearly_price`, `is_active`, `created_at`,
    `updated_at`, with an optional leading `-`.

    Args:
        page (int | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedSubscriptionPlanList]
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
    body: ListQueryRequestRequest
    | ListQueryRequestRequest
    | ListQueryRequestRequest
    | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedSubscriptionPlanList | None:
    """Query subscription plans (admin only)

     Query list records with optional filters and pagination in the request body. Each filter object has
    `value`, `filter_type` (starts_with, includes, ends_with, equals, greater_than,
    greater_than_or_equal_to, less_than, less_than_or_equal_to), and `properties`. Multiple filters are
    ANDed; multiple properties within one filter are ORed. Allowed properties for this endpoint:
    `created_at` (datetime), `is_active` (boolean), `monthly_price` (double), `name` (string), `scope`
    (string), `slug` (string), `updated_at` (datetime), `yearly_price` (double). Optional `ordering` is
    one of `scope`, `name`, `slug`, `monthly_price`, `yearly_price`, `is_active`, `created_at`,
    `updated_at`, with an optional leading `-`.

    Args:
        page (int | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):
        body (ListQueryRequestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedSubscriptionPlanList
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            page=page,
        )
    ).parsed
