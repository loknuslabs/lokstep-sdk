from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.beta_tester_activity import BetaTesterActivity
from ...models.beta_tester_activity_request import BetaTesterActivityRequest
from ...models.paginated_beta_tester_activity_list import PaginatedBetaTesterActivityList
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    *,
    body: BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | Unset = UNSET,
    beta_program: str | Unset = UNSET,
    page: int | Unset = UNSET,
    tester: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["beta_program"] = beta_program

    params["page"] = page

    params["tester"] = tester

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/beta-tester-activity/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    if isinstance(body, BetaTesterActivityRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, BetaTesterActivityRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, BetaTesterActivityRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BetaTesterActivity | PaginatedBetaTesterActivityList | None:
    if response.status_code == 200:
        response_200 = PaginatedBetaTesterActivityList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = BetaTesterActivity.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BetaTesterActivity | PaginatedBetaTesterActivityList]:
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
    body: BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | Unset = UNSET,
    beta_program: str | Unset = UNSET,
    page: int | Unset = UNSET,
    tester: str | Unset = UNSET,
) -> Response[BetaTesterActivity | PaginatedBetaTesterActivityList]:
    """List or create beta tester activity (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        beta_program (str | Unset):
        page (int | Unset):
        tester (str | Unset):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTesterActivity | PaginatedBetaTesterActivityList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
        beta_program=beta_program,
        page=page,
        tester=tester,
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
    body: BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | Unset = UNSET,
    beta_program: str | Unset = UNSET,
    page: int | Unset = UNSET,
    tester: str | Unset = UNSET,
) -> BetaTesterActivity | PaginatedBetaTesterActivityList | None:
    """List or create beta tester activity (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        beta_program (str | Unset):
        page (int | Unset):
        tester (str | Unset):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTesterActivity | PaginatedBetaTesterActivityList
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
        body=body,
        beta_program=beta_program,
        page=page,
        tester=tester,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | Unset = UNSET,
    beta_program: str | Unset = UNSET,
    page: int | Unset = UNSET,
    tester: str | Unset = UNSET,
) -> Response[BetaTesterActivity | PaginatedBetaTesterActivityList]:
    """List or create beta tester activity (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        beta_program (str | Unset):
        page (int | Unset):
        tester (str | Unset):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTesterActivity | PaginatedBetaTesterActivityList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
        beta_program=beta_program,
        page=page,
        tester=tester,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | Unset = UNSET,
    beta_program: str | Unset = UNSET,
    page: int | Unset = UNSET,
    tester: str | Unset = UNSET,
) -> BetaTesterActivity | PaginatedBetaTesterActivityList | None:
    """List or create beta tester activity (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        beta_program (str | Unset):
        page (int | Unset):
        tester (str | Unset):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTesterActivity | PaginatedBetaTesterActivityList
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
            body=body,
            beta_program=beta_program,
            page=page,
            tester=tester,
        )
    ).parsed
