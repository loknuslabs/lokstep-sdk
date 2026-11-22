from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paginated_beta_tester_activity_list import PaginatedBetaTesterActivityList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    build: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["build"] = build

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/beta-tester/activity/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedBetaTesterActivityList | None:
    if response.status_code == 200:
        response_200 = PaginatedBetaTesterActivityList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedBetaTesterActivityList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    build: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedBetaTesterActivityList]:
    """List beta tester activity (tester)

    Args:
        build (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedBetaTesterActivityList]
    """

    kwargs = _get_kwargs(
        build=build,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    build: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedBetaTesterActivityList | None:
    """List beta tester activity (tester)

    Args:
        build (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedBetaTesterActivityList
    """

    return sync_detailed(
        client=client,
        build=build,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    build: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedBetaTesterActivityList]:
    """List beta tester activity (tester)

    Args:
        build (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedBetaTesterActivityList]
    """

    kwargs = _get_kwargs(
        build=build,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    build: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedBetaTesterActivityList | None:
    """List beta tester activity (tester)

    Args:
        build (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedBetaTesterActivityList
    """

    return (
        await asyncio_detailed(
            client=client,
            build=build,
            page=page,
        )
    ).parsed
