from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.registration_status import RegistrationStatus
from ...types import Response


def _get_kwargs(
    app_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/public/apps/{app_id}/registration/".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> RegistrationStatus | None:
    if response.status_code == 200:
        response_200 = RegistrationStatus.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[RegistrationStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[RegistrationStatus]:
    """Retrieve an app's registration status

     Public, minimal answer to whether people can register for an application and how: `private`
    (closed), `beta` (invitation required) or `public` (open). Works for apps that are not in the public
    catalog. Returns 404 for unknown or inactive apps. The gate only protects registration flows that
    declare the app, so applications that need hard enforcement should also check access on their side.

    Args:
        app_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RegistrationStatus]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    *,
    client: AuthenticatedClient,
) -> RegistrationStatus | None:
    """Retrieve an app's registration status

     Public, minimal answer to whether people can register for an application and how: `private`
    (closed), `beta` (invitation required) or `public` (open). Works for apps that are not in the public
    catalog. Returns 404 for unknown or inactive apps. The gate only protects registration flows that
    declare the app, so applications that need hard enforcement should also check access on their side.

    Args:
        app_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RegistrationStatus
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[RegistrationStatus]:
    """Retrieve an app's registration status

     Public, minimal answer to whether people can register for an application and how: `private`
    (closed), `beta` (invitation required) or `public` (open). Works for apps that are not in the public
    catalog. Returns 404 for unknown or inactive apps. The gate only protects registration flows that
    declare the app, so applications that need hard enforcement should also check access on their side.

    Args:
        app_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RegistrationStatus]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    *,
    client: AuthenticatedClient,
) -> RegistrationStatus | None:
    """Retrieve an app's registration status

     Public, minimal answer to whether people can register for an application and how: `private`
    (closed), `beta` (invitation required) or `public` (open). Works for apps that are not in the public
    catalog. Returns 404 for unknown or inactive apps. The gate only protects registration flows that
    declare the app, so applications that need hard enforcement should also check access on their side.

    Args:
        app_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RegistrationStatus
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
        )
    ).parsed
