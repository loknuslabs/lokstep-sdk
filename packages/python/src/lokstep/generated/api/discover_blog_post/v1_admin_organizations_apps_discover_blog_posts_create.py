from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.blog_post import BlogPost
from ...models.blog_post_request import BlogPostRequest
from ...models.paginated_blog_post_list_list import PaginatedBlogPostListList
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    *,
    body: BlogPostRequest | BlogPostRequest | BlogPostRequest | Unset = UNSET,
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
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/discover/blog-posts/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    if isinstance(body, BlogPostRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, BlogPostRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, BlogPostRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BlogPost | PaginatedBlogPostListList | None:
    if response.status_code == 200:
        response_200 = PaginatedBlogPostListList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = BlogPost.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BlogPost | PaginatedBlogPostListList]:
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
    body: BlogPostRequest | BlogPostRequest | BlogPostRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[BlogPost | PaginatedBlogPostListList]:
    """List or create blog posts (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BlogPost | PaginatedBlogPostListList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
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
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BlogPostRequest | BlogPostRequest | BlogPostRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> BlogPost | PaginatedBlogPostListList | None:
    """List or create blog posts (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BlogPost | PaginatedBlogPostListList
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
        body=body,
        app=app,
        organization=organization,
        page=page,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BlogPostRequest | BlogPostRequest | BlogPostRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[BlogPost | PaginatedBlogPostListList]:
    """List or create blog posts (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BlogPost | PaginatedBlogPostListList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
        app=app,
        organization=organization,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BlogPostRequest | BlogPostRequest | BlogPostRequest | Unset = UNSET,
    app: str | Unset = UNSET,
    organization: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> BlogPost | PaginatedBlogPostListList | None:
    """List or create blog posts (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        app (str | Unset):
        organization (str | Unset):
        page (int | Unset):
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.
        body (BlogPostRequest): Stores markdown source or sanitized HTML, and exposes rendered
            HTML.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BlogPost | PaginatedBlogPostListList
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
            body=body,
            app=app,
            organization=organization,
            page=page,
        )
    ).parsed
