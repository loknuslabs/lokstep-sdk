from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_build_list import PaginatedBuildList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    status: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["app"] = app

    params["organization"] = organization

    params["page"] = page

    params["status"] = status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/builds/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedBuildList | None:
    if response.status_code == 200:
        response_200 = PaginatedBuildList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedBuildList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    status: str | Unset = UNSET,
) -> Response[PaginatedBuildList]:
    """List or create builds (non-admin)

     NON-ADMIN: List or create builds for apps in organizations you belong to. Creating and mutating
    builds requires owner or admin membership. Non–beta users only see stable builds; beta users also
    see beta builds. Revoked builds only come with `status=revoked`, for owners and admins, and without
    download links.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        status (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedBuildList]
    """

    kwargs = _get_kwargs(
        app=app,
        organization=organization,
        page=page,
        status=status,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    status: str | Unset = UNSET,
) -> PaginatedBuildList | None:
    """List or create builds (non-admin)

     NON-ADMIN: List or create builds for apps in organizations you belong to. Creating and mutating
    builds requires owner or admin membership. Non–beta users only see stable builds; beta users also
    see beta builds. Revoked builds only come with `status=revoked`, for owners and admins, and without
    download links.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        status (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedBuildList
    """

    return sync_detailed(
        client=client,
        app=app,
        organization=organization,
        page=page,
        status=status,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    status: str | Unset = UNSET,
) -> Response[PaginatedBuildList]:
    """List or create builds (non-admin)

     NON-ADMIN: List or create builds for apps in organizations you belong to. Creating and mutating
    builds requires owner or admin membership. Non–beta users only see stable builds; beta users also
    see beta builds. Revoked builds only come with `status=revoked`, for owners and admins, and without
    download links.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        status (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedBuildList]
    """

    kwargs = _get_kwargs(
        app=app,
        organization=organization,
        page=page,
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
    status: str | Unset = UNSET,
) -> PaginatedBuildList | None:
    """List or create builds (non-admin)

     NON-ADMIN: List or create builds for apps in organizations you belong to. Creating and mutating
    builds requires owner or admin membership. Non–beta users only see stable builds; beta users also
    see beta builds. Revoked builds only come with `status=revoked`, for owners and admins, and without
    download links.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        status (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedBuildList
    """

    return (
        await asyncio_detailed(
            client=client,
            app=app,
            organization=organization,
            page=page,
            status=status,
        )
    ).parsed
