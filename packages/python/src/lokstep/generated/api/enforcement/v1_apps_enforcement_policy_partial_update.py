from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.patched_policy_node_update_request import PatchedPolicyNodeUpdateRequest
from ...models.policy_node import PolicyNode
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: UUID,
    id: UUID,
    *,
    body: PatchedPolicyNodeUpdateRequest
    | PatchedPolicyNodeUpdateRequest
    | PatchedPolicyNodeUpdateRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/apps/{app_id}/enforcement/policy/{id}/".format(
            app_id=quote(str(app_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, PatchedPolicyNodeUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | PolicyNode | None:
    if response.status_code == 200:
        response_200 = PolicyNode.from_dict(response.json())

        return response_200

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | PolicyNode]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedPolicyNodeUpdateRequest
    | PatchedPolicyNodeUpdateRequest
    | PatchedPolicyNodeUpdateRequest
    | Unset = UNSET,
) -> Response[Any | PolicyNode]:
    """Update or delete a policy node

     User-scoped access: 404 for non-members, 403 when the role lacks the needed capability.

    Args:
        app_id (UUID):
        id (UUID):
        body (PatchedPolicyNodeUpdateRequest | Unset):
        body (PatchedPolicyNodeUpdateRequest | Unset):
        body (PatchedPolicyNodeUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PolicyNode]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedPolicyNodeUpdateRequest
    | PatchedPolicyNodeUpdateRequest
    | PatchedPolicyNodeUpdateRequest
    | Unset = UNSET,
) -> Any | PolicyNode | None:
    """Update or delete a policy node

     User-scoped access: 404 for non-members, 403 when the role lacks the needed capability.

    Args:
        app_id (UUID):
        id (UUID):
        body (PatchedPolicyNodeUpdateRequest | Unset):
        body (PatchedPolicyNodeUpdateRequest | Unset):
        body (PatchedPolicyNodeUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PolicyNode
    """

    return sync_detailed(
        app_id=app_id,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedPolicyNodeUpdateRequest
    | PatchedPolicyNodeUpdateRequest
    | PatchedPolicyNodeUpdateRequest
    | Unset = UNSET,
) -> Response[Any | PolicyNode]:
    """Update or delete a policy node

     User-scoped access: 404 for non-members, 403 when the role lacks the needed capability.

    Args:
        app_id (UUID):
        id (UUID):
        body (PatchedPolicyNodeUpdateRequest | Unset):
        body (PatchedPolicyNodeUpdateRequest | Unset):
        body (PatchedPolicyNodeUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PolicyNode]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedPolicyNodeUpdateRequest
    | PatchedPolicyNodeUpdateRequest
    | PatchedPolicyNodeUpdateRequest
    | Unset = UNSET,
) -> Any | PolicyNode | None:
    """Update or delete a policy node

     User-scoped access: 404 for non-members, 403 when the role lacks the needed capability.

    Args:
        app_id (UUID):
        id (UUID):
        body (PatchedPolicyNodeUpdateRequest | Unset):
        body (PatchedPolicyNodeUpdateRequest | Unset):
        body (PatchedPolicyNodeUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PolicyNode
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
