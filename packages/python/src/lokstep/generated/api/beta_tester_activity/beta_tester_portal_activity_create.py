from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.beta_tester_activity import BetaTesterActivity
from ...models.beta_tester_activity_request import BetaTesterActivityRequest
from typing import cast


def _get_kwargs(
    *,
    body: BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/beta-tester/activity/",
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
) -> BetaTesterActivity | None:
    if response.status_code == 201:
        response_201 = BetaTesterActivity.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BetaTesterActivity]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | Unset = UNSET,
) -> Response[BetaTesterActivity]:
    """Create beta tester activity (tester)

    Args:
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTesterActivity]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | Unset = UNSET,
) -> BetaTesterActivity | None:
    """Create beta tester activity (tester)

    Args:
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTesterActivity
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | Unset = UNSET,
) -> Response[BetaTesterActivity]:
    """Create beta tester activity (tester)

    Args:
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTesterActivity]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | BetaTesterActivityRequest
    | Unset = UNSET,
) -> BetaTesterActivity | None:
    """Create beta tester activity (tester)

    Args:
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):
        body (BetaTesterActivityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTesterActivity
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
