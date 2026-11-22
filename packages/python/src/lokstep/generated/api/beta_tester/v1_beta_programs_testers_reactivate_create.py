from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.beta_tester import BetaTester
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    tester_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/beta-programs/{id}/testers/{tester_id}/reactivate/".format(
            id=quote(str(id), safe=""),
            tester_id=quote(str(tester_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BetaTester | None:
    if response.status_code == 200:
        response_200 = BetaTester.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BetaTester]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    tester_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[BetaTester]:
    """Update beta tester membership

    Args:
        id (UUID):
        tester_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTester]
    """

    kwargs = _get_kwargs(
        id=id,
        tester_id=tester_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    tester_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> BetaTester | None:
    """Update beta tester membership

    Args:
        id (UUID):
        tester_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTester
    """

    return sync_detailed(
        id=id,
        tester_id=tester_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    tester_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[BetaTester]:
    """Update beta tester membership

    Args:
        id (UUID):
        tester_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTester]
    """

    kwargs = _get_kwargs(
        id=id,
        tester_id=tester_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    tester_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> BetaTester | None:
    """Update beta tester membership

    Args:
        id (UUID):
        tester_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTester
    """

    return (
        await asyncio_detailed(
            id=id,
            tester_id=tester_id,
            client=client,
        )
    ).parsed
