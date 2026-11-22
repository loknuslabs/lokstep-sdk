from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.app_subscription import AppSubscription
from ...models.patched_app_subscription_request import PatchedAppSubscriptionRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    id: UUID,
    *,
    body: PatchedAppSubscriptionRequest
    | PatchedAppSubscriptionRequest
    | PatchedAppSubscriptionRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/app-subscriptions/{id}/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, PatchedAppSubscriptionRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PatchedAppSubscriptionRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, PatchedAppSubscriptionRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AppSubscription | None:
    if response.status_code == 200:
        response_200 = AppSubscription.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AppSubscription]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: UUID,
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedAppSubscriptionRequest
    | PatchedAppSubscriptionRequest
    | PatchedAppSubscriptionRequest
    | Unset = UNSET,
) -> Response[AppSubscription]:
    """Retrieve, update, or delete an app subscription (admin only)

     ADMIN ONLY: Retrieve, update, or delete an app subscription.

    Args:
        organization_id (UUID):
        app_id (UUID):
        id (UUID):
        body (PatchedAppSubscriptionRequest | Unset):
        body (PatchedAppSubscriptionRequest | Unset):
        body (PatchedAppSubscriptionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppSubscription]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: UUID,
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedAppSubscriptionRequest
    | PatchedAppSubscriptionRequest
    | PatchedAppSubscriptionRequest
    | Unset = UNSET,
) -> AppSubscription | None:
    """Retrieve, update, or delete an app subscription (admin only)

     ADMIN ONLY: Retrieve, update, or delete an app subscription.

    Args:
        organization_id (UUID):
        app_id (UUID):
        id (UUID):
        body (PatchedAppSubscriptionRequest | Unset):
        body (PatchedAppSubscriptionRequest | Unset):
        body (PatchedAppSubscriptionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppSubscription
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedAppSubscriptionRequest
    | PatchedAppSubscriptionRequest
    | PatchedAppSubscriptionRequest
    | Unset = UNSET,
) -> Response[AppSubscription]:
    """Retrieve, update, or delete an app subscription (admin only)

     ADMIN ONLY: Retrieve, update, or delete an app subscription.

    Args:
        organization_id (UUID):
        app_id (UUID):
        id (UUID):
        body (PatchedAppSubscriptionRequest | Unset):
        body (PatchedAppSubscriptionRequest | Unset):
        body (PatchedAppSubscriptionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppSubscription]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedAppSubscriptionRequest
    | PatchedAppSubscriptionRequest
    | PatchedAppSubscriptionRequest
    | Unset = UNSET,
) -> AppSubscription | None:
    """Retrieve, update, or delete an app subscription (admin only)

     ADMIN ONLY: Retrieve, update, or delete an app subscription.

    Args:
        organization_id (UUID):
        app_id (UUID):
        id (UUID):
        body (PatchedAppSubscriptionRequest | Unset):
        body (PatchedAppSubscriptionRequest | Unset):
        body (PatchedAppSubscriptionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppSubscription
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
