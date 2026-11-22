from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.beta_program_analytics import BetaProgramAnalytics
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    end: str | Unset = UNSET,
    start: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["end"] = end

    params["start"] = start

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/beta-programs/{id}/analytics/".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BetaProgramAnalytics | None:
    if response.status_code == 200:
        response_200 = BetaProgramAnalytics.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BetaProgramAnalytics]:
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
    end: str | Unset = UNSET,
    start: str | Unset = UNSET,
) -> Response[BetaProgramAnalytics]:
    """Beta program analytics

    Args:
        id (UUID):
        end (str | Unset):
        start (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaProgramAnalytics]
    """

    kwargs = _get_kwargs(
        id=id,
        end=end,
        start=start,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    end: str | Unset = UNSET,
    start: str | Unset = UNSET,
) -> BetaProgramAnalytics | None:
    """Beta program analytics

    Args:
        id (UUID):
        end (str | Unset):
        start (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaProgramAnalytics
    """

    return sync_detailed(
        id=id,
        client=client,
        end=end,
        start=start,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    end: str | Unset = UNSET,
    start: str | Unset = UNSET,
) -> Response[BetaProgramAnalytics]:
    """Beta program analytics

    Args:
        id (UUID):
        end (str | Unset):
        start (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaProgramAnalytics]
    """

    kwargs = _get_kwargs(
        id=id,
        end=end,
        start=start,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    end: str | Unset = UNSET,
    start: str | Unset = UNSET,
) -> BetaProgramAnalytics | None:
    """Beta program analytics

    Args:
        id (UUID):
        end (str | Unset):
        start (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaProgramAnalytics
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            end=end,
            start=start,
        )
    ).parsed
