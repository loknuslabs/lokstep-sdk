from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.blog_category import BlogCategory
from ...models.patched_blog_category_request import PatchedBlogCategoryRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: PatchedBlogCategoryRequest
    | PatchedBlogCategoryRequest
    | PatchedBlogCategoryRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/discover/blog-categories/{id}/".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, PatchedBlogCategoryRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BlogCategory | None:
    if response.status_code == 200:
        response_200 = BlogCategory.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BlogCategory]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBlogCategoryRequest
    | PatchedBlogCategoryRequest
    | PatchedBlogCategoryRequest
    | Unset = UNSET,
) -> Response[BlogCategory]:
    """Retrieve, update, or delete a blog category (organization)

     Deleting a category keeps its entries, without a category.

    Args:
        id (UUID):
        body (PatchedBlogCategoryRequest | Unset):
        body (PatchedBlogCategoryRequest | Unset):
        body (PatchedBlogCategoryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BlogCategory]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBlogCategoryRequest
    | PatchedBlogCategoryRequest
    | PatchedBlogCategoryRequest
    | Unset = UNSET,
) -> BlogCategory | None:
    """Retrieve, update, or delete a blog category (organization)

     Deleting a category keeps its entries, without a category.

    Args:
        id (UUID):
        body (PatchedBlogCategoryRequest | Unset):
        body (PatchedBlogCategoryRequest | Unset):
        body (PatchedBlogCategoryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BlogCategory
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBlogCategoryRequest
    | PatchedBlogCategoryRequest
    | PatchedBlogCategoryRequest
    | Unset = UNSET,
) -> Response[BlogCategory]:
    """Retrieve, update, or delete a blog category (organization)

     Deleting a category keeps its entries, without a category.

    Args:
        id (UUID):
        body (PatchedBlogCategoryRequest | Unset):
        body (PatchedBlogCategoryRequest | Unset):
        body (PatchedBlogCategoryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BlogCategory]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBlogCategoryRequest
    | PatchedBlogCategoryRequest
    | PatchedBlogCategoryRequest
    | Unset = UNSET,
) -> BlogCategory | None:
    """Retrieve, update, or delete a blog category (organization)

     Deleting a category keeps its entries, without a category.

    Args:
        id (UUID):
        body (PatchedBlogCategoryRequest | Unset):
        body (PatchedBlogCategoryRequest | Unset):
        body (PatchedBlogCategoryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BlogCategory
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
