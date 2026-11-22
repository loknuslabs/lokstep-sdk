from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.beta_program import BetaProgram
from ...models.patched_beta_program_request import PatchedBetaProgramRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    body: PatchedBetaProgramRequest
    | PatchedBetaProgramRequest
    | PatchedBetaProgramRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/beta-programs/{id}/".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, PatchedBetaProgramRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PatchedBetaProgramRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, PatchedBetaProgramRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BetaProgram | None:
    if response.status_code == 200:
        response_200 = BetaProgram.from_dict(response.json())

        return response_200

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
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBetaProgramRequest
    | PatchedBetaProgramRequest
    | PatchedBetaProgramRequest
    | Unset = UNSET,
) -> Response[BetaProgram]:
    """Retrieve, update, or delete a beta program (organization)

     ORGANIZATION: Retrieve programs in your organization. Update and delete require owner or admin
    access.

    Args:
        id (UUID):
        body (PatchedBetaProgramRequest | Unset):
        body (PatchedBetaProgramRequest | Unset):
        body (PatchedBetaProgramRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaProgram]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBetaProgramRequest
    | PatchedBetaProgramRequest
    | PatchedBetaProgramRequest
    | Unset = UNSET,
) -> BetaProgram | None:
    """Retrieve, update, or delete a beta program (organization)

     ORGANIZATION: Retrieve programs in your organization. Update and delete require owner or admin
    access.

    Args:
        id (UUID):
        body (PatchedBetaProgramRequest | Unset):
        body (PatchedBetaProgramRequest | Unset):
        body (PatchedBetaProgramRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaProgram
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBetaProgramRequest
    | PatchedBetaProgramRequest
    | PatchedBetaProgramRequest
    | Unset = UNSET,
) -> Response[BetaProgram]:
    """Retrieve, update, or delete a beta program (organization)

     ORGANIZATION: Retrieve programs in your organization. Update and delete require owner or admin
    access.

    Args:
        id (UUID):
        body (PatchedBetaProgramRequest | Unset):
        body (PatchedBetaProgramRequest | Unset):
        body (PatchedBetaProgramRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaProgram]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBetaProgramRequest
    | PatchedBetaProgramRequest
    | PatchedBetaProgramRequest
    | Unset = UNSET,
) -> BetaProgram | None:
    """Retrieve, update, or delete a beta program (organization)

     ORGANIZATION: Retrieve programs in your organization. Update and delete require owner or admin
    access.

    Args:
        id (UUID):
        body (PatchedBetaProgramRequest | Unset):
        body (PatchedBetaProgramRequest | Unset):
        body (PatchedBetaProgramRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaProgram
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
