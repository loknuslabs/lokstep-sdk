from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.beta_invitation import BetaInvitation
from ...models.beta_invitation_bulk_request import BetaInvitationBulkRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BetaInvitationBulkRequest
    | BetaInvitationBulkRequest
    | BetaInvitationBulkRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/beta-invitations/bulk/",
    }

    if isinstance(body, BetaInvitationBulkRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[BetaInvitation] | None:
    if response.status_code == 201:
        response_201 = []
        _response_201 = response.json()
        for response_201_item_data in _response_201:
            response_201_item = BetaInvitation.from_dict(response_201_item_data)

            response_201.append(response_201_item)

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[BetaInvitation]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaInvitationBulkRequest
    | BetaInvitationBulkRequest
    | BetaInvitationBulkRequest
    | Unset = UNSET,
) -> Response[list[BetaInvitation]]:
    """Invite multiple beta testers

     Invite each address on its own. An address that fails doesn't stop the others and is missing from
    the answer. When all of them fail, the answer is the first error. Use `/api/v1/beta-
    invitations/bulk/results/` to learn what became of each address.

    Args:
        body (BetaInvitationBulkRequest):
        body (BetaInvitationBulkRequest):
        body (BetaInvitationBulkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[BetaInvitation]]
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
    body: BetaInvitationBulkRequest
    | BetaInvitationBulkRequest
    | BetaInvitationBulkRequest
    | Unset = UNSET,
) -> list[BetaInvitation] | None:
    """Invite multiple beta testers

     Invite each address on its own. An address that fails doesn't stop the others and is missing from
    the answer. When all of them fail, the answer is the first error. Use `/api/v1/beta-
    invitations/bulk/results/` to learn what became of each address.

    Args:
        body (BetaInvitationBulkRequest):
        body (BetaInvitationBulkRequest):
        body (BetaInvitationBulkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[BetaInvitation]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaInvitationBulkRequest
    | BetaInvitationBulkRequest
    | BetaInvitationBulkRequest
    | Unset = UNSET,
) -> Response[list[BetaInvitation]]:
    """Invite multiple beta testers

     Invite each address on its own. An address that fails doesn't stop the others and is missing from
    the answer. When all of them fail, the answer is the first error. Use `/api/v1/beta-
    invitations/bulk/results/` to learn what became of each address.

    Args:
        body (BetaInvitationBulkRequest):
        body (BetaInvitationBulkRequest):
        body (BetaInvitationBulkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[BetaInvitation]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BetaInvitationBulkRequest
    | BetaInvitationBulkRequest
    | BetaInvitationBulkRequest
    | Unset = UNSET,
) -> list[BetaInvitation] | None:
    """Invite multiple beta testers

     Invite each address on its own. An address that fails doesn't stop the others and is missing from
    the answer. When all of them fail, the answer is the first error. Use `/api/v1/beta-
    invitations/bulk/results/` to learn what became of each address.

    Args:
        body (BetaInvitationBulkRequest):
        body (BetaInvitationBulkRequest):
        body (BetaInvitationBulkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[BetaInvitation]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
