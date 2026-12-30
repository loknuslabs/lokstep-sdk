from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.user_entitlements import UserEntitlements
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    app: UUID | Unset = UNSET,
    details: bool | Unset = UNSET,
    organization: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_app: str | Unset = UNSET
    if not isinstance(app, Unset):
        json_app = str(app)
    params["app"] = json_app

    params["details"] = details

    json_organization: str | Unset = UNSET
    if not isinstance(organization, Unset):
        json_organization = str(organization)
    params["organization"] = json_organization

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/user/entitlements/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> UserEntitlements | None:
    if response.status_code == 200:
        response_200 = UserEntitlements.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[UserEntitlements]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    app: UUID | Unset = UNSET,
    details: bool | Unset = UNSET,
    organization: UUID | Unset = UNSET,
) -> Response[UserEntitlements]:
    """Retrieve entitlements for the signed-in user

     Returns the organizations and applications the current user can access, with
    read/create/update/delete flags. Staff receive every organization. Optional organization and app
    query parameters narrow the result to one scope.

    Args:
        app (UUID | Unset):
        details (bool | Unset):
        organization (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UserEntitlements]
    """

    kwargs = _get_kwargs(
        app=app,
        details=details,
        organization=organization,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    app: UUID | Unset = UNSET,
    details: bool | Unset = UNSET,
    organization: UUID | Unset = UNSET,
) -> UserEntitlements | None:
    """Retrieve entitlements for the signed-in user

     Returns the organizations and applications the current user can access, with
    read/create/update/delete flags. Staff receive every organization. Optional organization and app
    query parameters narrow the result to one scope.

    Args:
        app (UUID | Unset):
        details (bool | Unset):
        organization (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UserEntitlements
    """

    return sync_detailed(
        client=client,
        app=app,
        details=details,
        organization=organization,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    app: UUID | Unset = UNSET,
    details: bool | Unset = UNSET,
    organization: UUID | Unset = UNSET,
) -> Response[UserEntitlements]:
    """Retrieve entitlements for the signed-in user

     Returns the organizations and applications the current user can access, with
    read/create/update/delete flags. Staff receive every organization. Optional organization and app
    query parameters narrow the result to one scope.

    Args:
        app (UUID | Unset):
        details (bool | Unset):
        organization (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UserEntitlements]
    """

    kwargs = _get_kwargs(
        app=app,
        details=details,
        organization=organization,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    app: UUID | Unset = UNSET,
    details: bool | Unset = UNSET,
    organization: UUID | Unset = UNSET,
) -> UserEntitlements | None:
    """Retrieve entitlements for the signed-in user

     Returns the organizations and applications the current user can access, with
    read/create/update/delete flags. Staff receive every organization. Optional organization and app
    query parameters narrow the result to one scope.

    Args:
        app (UUID | Unset):
        details (bool | Unset):
        organization (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UserEntitlements
    """

    return (
        await asyncio_detailed(
            client=client,
            app=app,
            details=details,
            organization=organization,
        )
    ).parsed
