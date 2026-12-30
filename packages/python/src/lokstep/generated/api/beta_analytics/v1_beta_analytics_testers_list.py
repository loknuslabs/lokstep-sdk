from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.beta_tester_analytics import BetaTesterAnalytics
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    end: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
    organization: str,
    page: int | Unset = UNSET,
    start: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["end"] = end

    params["include_archived"] = include_archived

    params["organization"] = organization

    params["page"] = page

    params["start"] = start

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/beta-analytics/testers/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[BetaTesterAnalytics] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = BetaTesterAnalytics.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[BetaTesterAnalytics]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    end: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
    organization: str,
    page: int | Unset = UNSET,
    start: str | Unset = UNSET,
) -> Response[list[BetaTesterAnalytics]]:
    """Beta tester analytics

     At most 500 testers per page. Counts every beta program of the organization. People who only have a
    role on some of its apps get the programs of those apps.

    Args:
        end (str | Unset):
        include_archived (bool | Unset):
        organization (str):
        page (int | Unset):
        start (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[BetaTesterAnalytics]]
    """

    kwargs = _get_kwargs(
        end=end,
        include_archived=include_archived,
        organization=organization,
        page=page,
        start=start,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    end: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
    organization: str,
    page: int | Unset = UNSET,
    start: str | Unset = UNSET,
) -> list[BetaTesterAnalytics] | None:
    """Beta tester analytics

     At most 500 testers per page. Counts every beta program of the organization. People who only have a
    role on some of its apps get the programs of those apps.

    Args:
        end (str | Unset):
        include_archived (bool | Unset):
        organization (str):
        page (int | Unset):
        start (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[BetaTesterAnalytics]
    """

    return sync_detailed(
        client=client,
        end=end,
        include_archived=include_archived,
        organization=organization,
        page=page,
        start=start,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    end: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
    organization: str,
    page: int | Unset = UNSET,
    start: str | Unset = UNSET,
) -> Response[list[BetaTesterAnalytics]]:
    """Beta tester analytics

     At most 500 testers per page. Counts every beta program of the organization. People who only have a
    role on some of its apps get the programs of those apps.

    Args:
        end (str | Unset):
        include_archived (bool | Unset):
        organization (str):
        page (int | Unset):
        start (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[BetaTesterAnalytics]]
    """

    kwargs = _get_kwargs(
        end=end,
        include_archived=include_archived,
        organization=organization,
        page=page,
        start=start,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    end: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
    organization: str,
    page: int | Unset = UNSET,
    start: str | Unset = UNSET,
) -> list[BetaTesterAnalytics] | None:
    """Beta tester analytics

     At most 500 testers per page. Counts every beta program of the organization. People who only have a
    role on some of its apps get the programs of those apps.

    Args:
        end (str | Unset):
        include_archived (bool | Unset):
        organization (str):
        page (int | Unset):
        start (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[BetaTesterAnalytics]
    """

    return (
        await asyncio_detailed(
            client=client,
            end=end,
            include_archived=include_archived,
            organization=organization,
            page=page,
            start=start,
        )
    ).parsed
