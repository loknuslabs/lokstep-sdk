from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_blog_post_list_list import PaginatedBlogPostListList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    app: str,
    category: UUID | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["app"] = app

    json_category: str | Unset = UNSET
    if not isinstance(category, Unset):
        json_category = str(category)
    params["category"] = json_category

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/public/discover/blog-posts/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedBlogPostListList | None:
    if response.status_code == 200:
        response_200 = PaginatedBlogPostListList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedBlogPostListList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    app: str,
    category: UUID | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedBlogPostListList]:
    """List published blog posts (public)

    Args:
        app (str):
        category (UUID | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedBlogPostListList]
    """

    kwargs = _get_kwargs(
        app=app,
        category=category,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    app: str,
    category: UUID | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedBlogPostListList | None:
    """List published blog posts (public)

    Args:
        app (str):
        category (UUID | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedBlogPostListList
    """

    return sync_detailed(
        client=client,
        app=app,
        category=category,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    app: str,
    category: UUID | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedBlogPostListList]:
    """List published blog posts (public)

    Args:
        app (str):
        category (UUID | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedBlogPostListList]
    """

    kwargs = _get_kwargs(
        app=app,
        category=category,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    app: str,
    category: UUID | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedBlogPostListList | None:
    """List published blog posts (public)

    Args:
        app (str):
        category (UUID | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedBlogPostListList
    """

    return (
        await asyncio_detailed(
            client=client,
            app=app,
            category=category,
            page=page,
        )
    ).parsed
