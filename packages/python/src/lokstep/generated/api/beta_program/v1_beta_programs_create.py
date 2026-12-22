from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.beta_program import BetaProgram
from ...models.beta_program_request import BetaProgramRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BetaProgramRequest | BetaProgramRequest | BetaProgramRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["app"] = app

    params["organization"] = organization

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/beta-programs/",
        "params": params,
    }

    if isinstance(body, BetaProgramRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BetaProgram | None:
    if response.status_code == 201:
        response_201 = BetaProgram.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BetaProgram]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaProgramRequest | BetaProgramRequest | BetaProgramRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[BetaProgram]:
    """List or create beta programs (organization)

     ORGANIZATION: List beta programs for apps in organizations where you are owner, admin, or developer.
    Creating programs requires owner or admin access.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BetaProgramRequest):
        body (BetaProgramRequest):
        body (BetaProgramRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaProgram]
    """

    kwargs = _get_kwargs(
        body=body,
        app=app,
        organization=organization,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BetaProgramRequest | BetaProgramRequest | BetaProgramRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> BetaProgram | None:
    """List or create beta programs (organization)

     ORGANIZATION: List beta programs for apps in organizations where you are owner, admin, or developer.
    Creating programs requires owner or admin access.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BetaProgramRequest):
        body (BetaProgramRequest):
        body (BetaProgramRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaProgram
    """

    return sync_detailed(
        client=client,
        body=body,
        app=app,
        organization=organization,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaProgramRequest | BetaProgramRequest | BetaProgramRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[BetaProgram]:
    """List or create beta programs (organization)

     ORGANIZATION: List beta programs for apps in organizations where you are owner, admin, or developer.
    Creating programs requires owner or admin access.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BetaProgramRequest):
        body (BetaProgramRequest):
        body (BetaProgramRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaProgram]
    """

    kwargs = _get_kwargs(
        body=body,
        app=app,
        organization=organization,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BetaProgramRequest | BetaProgramRequest | BetaProgramRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> BetaProgram | None:
    """List or create beta programs (organization)

     ORGANIZATION: List beta programs for apps in organizations where you are owner, admin, or developer.
    Creating programs requires owner or admin access.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BetaProgramRequest):
        body (BetaProgramRequest):
        body (BetaProgramRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaProgram
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            app=app,
            organization=organization,
            page=page,
        )
    ).parsed
