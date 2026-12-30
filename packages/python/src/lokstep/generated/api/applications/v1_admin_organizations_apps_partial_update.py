from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.app import App
from ...models.patched_app_request import PatchedAppRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    *,
    body: PatchedAppRequest | PatchedAppRequest | PatchedAppRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
    }

    if isinstance(body, PatchedAppRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> App | None:
    if response.status_code == 200:
        response_200 = App.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[App]:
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
    body: PatchedAppRequest | PatchedAppRequest | PatchedAppRequest | Unset = UNSET,
) -> Response[App]:
    """Retrieve, update, or delete an app (admin only)

     ADMIN ONLY: Retrieve, update, or delete an app within the selected organization. Another
    `organization` moves the app: its GitHub repositories are unlinked, and the answer is 409 with the
    `blockers` while beta programs, subscriptions or Stripe records belong to the old one.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedAppRequest | Unset):
        body (PatchedAppRequest | Unset):
        body (PatchedAppRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[App]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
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
    body: PatchedAppRequest | PatchedAppRequest | PatchedAppRequest | Unset = UNSET,
) -> App | None:
    """Retrieve, update, or delete an app (admin only)

     ADMIN ONLY: Retrieve, update, or delete an app within the selected organization. Another
    `organization` moves the app: its GitHub repositories are unlinked, and the answer is 409 with the
    `blockers` while beta programs, subscriptions or Stripe records belong to the old one.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedAppRequest | Unset):
        body (PatchedAppRequest | Unset):
        body (PatchedAppRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        App
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedAppRequest | PatchedAppRequest | PatchedAppRequest | Unset = UNSET,
) -> Response[App]:
    """Retrieve, update, or delete an app (admin only)

     ADMIN ONLY: Retrieve, update, or delete an app within the selected organization. Another
    `organization` moves the app: its GitHub repositories are unlinked, and the answer is 409 with the
    `blockers` while beta programs, subscriptions or Stripe records belong to the old one.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedAppRequest | Unset):
        body (PatchedAppRequest | Unset):
        body (PatchedAppRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[App]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedAppRequest | PatchedAppRequest | PatchedAppRequest | Unset = UNSET,
) -> App | None:
    """Retrieve, update, or delete an app (admin only)

     ADMIN ONLY: Retrieve, update, or delete an app within the selected organization. Another
    `organization` moves the app: its GitHub repositories are unlinked, and the answer is 409 with the
    `blockers` while beta programs, subscriptions or Stripe records belong to the old one.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedAppRequest | Unset):
        body (PatchedAppRequest | Unset):
        body (PatchedAppRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        App
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
