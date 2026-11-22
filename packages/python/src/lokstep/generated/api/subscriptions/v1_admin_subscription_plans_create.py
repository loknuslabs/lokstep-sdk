from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paginated_subscription_plan_list import PaginatedSubscriptionPlanList
from ...models.subscription_plan import SubscriptionPlan
from ...models.subscription_plan_request import SubscriptionPlanRequest
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: SubscriptionPlanRequest
    | SubscriptionPlanRequest
    | SubscriptionPlanRequest
    | Unset = UNSET,
    app: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    scope: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["app"] = app

    params["is_active"] = is_active

    params["organization"] = organization

    params["page"] = page

    params["scope"] = scope

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/subscription-plans/",
        "params": params,
    }

    if isinstance(body, SubscriptionPlanRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, SubscriptionPlanRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, SubscriptionPlanRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedSubscriptionPlanList | SubscriptionPlan | None:
    if response.status_code == 200:
        response_200 = PaginatedSubscriptionPlanList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = SubscriptionPlan.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedSubscriptionPlanList | SubscriptionPlan]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionPlanRequest
    | SubscriptionPlanRequest
    | SubscriptionPlanRequest
    | Unset = UNSET,
    app: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    scope: str | Unset = UNSET,
) -> Response[PaginatedSubscriptionPlanList | SubscriptionPlan]:
    """List or create subscription plans (admin only)

    Args:
        app (str | Unset):
        is_active (bool | Unset):
        organization (str | Unset):
        page (int | Unset):
        scope (str | Unset):
        body (SubscriptionPlanRequest):
        body (SubscriptionPlanRequest):
        body (SubscriptionPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedSubscriptionPlanList | SubscriptionPlan]
    """

    kwargs = _get_kwargs(
        body=body,
        app=app,
        is_active=is_active,
        organization=organization,
        page=page,
        scope=scope,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionPlanRequest
    | SubscriptionPlanRequest
    | SubscriptionPlanRequest
    | Unset = UNSET,
    app: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    scope: str | Unset = UNSET,
) -> PaginatedSubscriptionPlanList | SubscriptionPlan | None:
    """List or create subscription plans (admin only)

    Args:
        app (str | Unset):
        is_active (bool | Unset):
        organization (str | Unset):
        page (int | Unset):
        scope (str | Unset):
        body (SubscriptionPlanRequest):
        body (SubscriptionPlanRequest):
        body (SubscriptionPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedSubscriptionPlanList | SubscriptionPlan
    """

    return sync_detailed(
        client=client,
        body=body,
        app=app,
        is_active=is_active,
        organization=organization,
        page=page,
        scope=scope,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionPlanRequest
    | SubscriptionPlanRequest
    | SubscriptionPlanRequest
    | Unset = UNSET,
    app: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    scope: str | Unset = UNSET,
) -> Response[PaginatedSubscriptionPlanList | SubscriptionPlan]:
    """List or create subscription plans (admin only)

    Args:
        app (str | Unset):
        is_active (bool | Unset):
        organization (str | Unset):
        page (int | Unset):
        scope (str | Unset):
        body (SubscriptionPlanRequest):
        body (SubscriptionPlanRequest):
        body (SubscriptionPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedSubscriptionPlanList | SubscriptionPlan]
    """

    kwargs = _get_kwargs(
        body=body,
        app=app,
        is_active=is_active,
        organization=organization,
        page=page,
        scope=scope,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionPlanRequest
    | SubscriptionPlanRequest
    | SubscriptionPlanRequest
    | Unset = UNSET,
    app: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    scope: str | Unset = UNSET,
) -> PaginatedSubscriptionPlanList | SubscriptionPlan | None:
    """List or create subscription plans (admin only)

    Args:
        app (str | Unset):
        is_active (bool | Unset):
        organization (str | Unset):
        page (int | Unset):
        scope (str | Unset):
        body (SubscriptionPlanRequest):
        body (SubscriptionPlanRequest):
        body (SubscriptionPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedSubscriptionPlanList | SubscriptionPlan
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            app=app,
            is_active=is_active,
            organization=organization,
            page=page,
            scope=scope,
        )
    ).parsed
