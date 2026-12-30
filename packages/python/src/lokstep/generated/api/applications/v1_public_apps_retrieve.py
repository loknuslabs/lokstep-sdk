from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.public_app import PublicApp
from ...types import Response


def _get_kwargs(
    org_slug: str,
    app_slug: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/public/apps/{org_slug}/{app_slug}/".format(
            org_slug=quote(str(org_slug), safe=""),
            app_slug=quote(str(app_slug), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PublicApp | None:
    if response.status_code == 200:
        response_200 = PublicApp.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PublicApp]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_slug: str,
    app_slug: str,
    *,
    client: AuthenticatedClient,
) -> Response[PublicApp]:
    """Retrieve a public app

     Public app profile addressed by organization slug and app slug. Slugs from before a rename work too;
    the answer has the current ones. Returns 404 when the app is not listed.

    Args:
        org_slug (str):
        app_slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PublicApp]
    """

    kwargs = _get_kwargs(
        org_slug=org_slug,
        app_slug=app_slug,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_slug: str,
    app_slug: str,
    *,
    client: AuthenticatedClient,
) -> PublicApp | None:
    """Retrieve a public app

     Public app profile addressed by organization slug and app slug. Slugs from before a rename work too;
    the answer has the current ones. Returns 404 when the app is not listed.

    Args:
        org_slug (str):
        app_slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PublicApp
    """

    return sync_detailed(
        org_slug=org_slug,
        app_slug=app_slug,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_slug: str,
    app_slug: str,
    *,
    client: AuthenticatedClient,
) -> Response[PublicApp]:
    """Retrieve a public app

     Public app profile addressed by organization slug and app slug. Slugs from before a rename work too;
    the answer has the current ones. Returns 404 when the app is not listed.

    Args:
        org_slug (str):
        app_slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PublicApp]
    """

    kwargs = _get_kwargs(
        org_slug=org_slug,
        app_slug=app_slug,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_slug: str,
    app_slug: str,
    *,
    client: AuthenticatedClient,
) -> PublicApp | None:
    """Retrieve a public app

     Public app profile addressed by organization slug and app slug. Slugs from before a rename work too;
    the answer has the current ones. Returns 404 when the app is not listed.

    Args:
        org_slug (str):
        app_slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PublicApp
    """

    return (
        await asyncio_detailed(
            org_slug=org_slug,
            app_slug=app_slug,
            client=client,
        )
    ).parsed
