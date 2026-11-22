from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.build import Build
from ...models.build_request import BuildRequest
from ...models.paginated_build_list import PaginatedBuildList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: BuildRequest | BuildRequest | BuildRequest | Unset = UNSET,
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
        "url": "/api/v1/builds/",
        "params": params,
    }

    if isinstance(body, BuildRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, BuildRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, BuildRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Build | PaginatedBuildList | None:
    if response.status_code == 200:
        response_200 = PaginatedBuildList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = Build.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Build | PaginatedBuildList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BuildRequest | BuildRequest | BuildRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Build | PaginatedBuildList]:
    """List or create builds (non-admin)

     NON-ADMIN: List or create builds for apps in organizations you belong to. Creating and mutating
    builds requires owner or admin membership. Non–beta users only see stable builds; beta users also
    see beta builds.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BuildRequest):
        body (BuildRequest):
        body (BuildRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Build | PaginatedBuildList]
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
    body: BuildRequest | BuildRequest | BuildRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Build | PaginatedBuildList | None:
    """List or create builds (non-admin)

     NON-ADMIN: List or create builds for apps in organizations you belong to. Creating and mutating
    builds requires owner or admin membership. Non–beta users only see stable builds; beta users also
    see beta builds.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BuildRequest):
        body (BuildRequest):
        body (BuildRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Build | PaginatedBuildList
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
    body: BuildRequest | BuildRequest | BuildRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Build | PaginatedBuildList]:
    """List or create builds (non-admin)

     NON-ADMIN: List or create builds for apps in organizations you belong to. Creating and mutating
    builds requires owner or admin membership. Non–beta users only see stable builds; beta users also
    see beta builds.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BuildRequest):
        body (BuildRequest):
        body (BuildRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Build | PaginatedBuildList]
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
    body: BuildRequest | BuildRequest | BuildRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Build | PaginatedBuildList | None:
    """List or create builds (non-admin)

     NON-ADMIN: List or create builds for apps in organizations you belong to. Creating and mutating
    builds requires owner or admin membership. Non–beta users only see stable builds; beta users also
    see beta builds.

    Args:
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BuildRequest):
        body (BuildRequest):
        body (BuildRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Build | PaginatedBuildList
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
