from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.feedback_item import FeedbackItem
from ...models.feedback_item_request import FeedbackItemRequest
from ...models.paginated_feedback_item_list_list import PaginatedFeedbackItemListList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: FeedbackItemRequest | FeedbackItemRequest | FeedbackItemRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/feedback-items/",
        "params": params,
    }

    if isinstance(body, FeedbackItemRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, FeedbackItemRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, FeedbackItemRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> FeedbackItem | PaginatedFeedbackItemListList | None:
    if response.status_code == 200:
        response_200 = PaginatedFeedbackItemListList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = FeedbackItem.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[FeedbackItem | PaginatedFeedbackItemListList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: FeedbackItemRequest | FeedbackItemRequest | FeedbackItemRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[FeedbackItem | PaginatedFeedbackItemListList]:
    """List or create feedback items

     AUTHENTICATED: List the feedback items you own or that belong to your organizations, or create a new
    one. Created items are always owned by the authenticated user.

    Args:
        page (int | Unset):
        body (FeedbackItemRequest):
        body (FeedbackItemRequest):
        body (FeedbackItemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeedbackItem | PaginatedFeedbackItemListList]
    """

    kwargs = _get_kwargs(
        body=body,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: FeedbackItemRequest | FeedbackItemRequest | FeedbackItemRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> FeedbackItem | PaginatedFeedbackItemListList | None:
    """List or create feedback items

     AUTHENTICATED: List the feedback items you own or that belong to your organizations, or create a new
    one. Created items are always owned by the authenticated user.

    Args:
        page (int | Unset):
        body (FeedbackItemRequest):
        body (FeedbackItemRequest):
        body (FeedbackItemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeedbackItem | PaginatedFeedbackItemListList
    """

    return sync_detailed(
        client=client,
        body=body,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: FeedbackItemRequest | FeedbackItemRequest | FeedbackItemRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[FeedbackItem | PaginatedFeedbackItemListList]:
    """List or create feedback items

     AUTHENTICATED: List the feedback items you own or that belong to your organizations, or create a new
    one. Created items are always owned by the authenticated user.

    Args:
        page (int | Unset):
        body (FeedbackItemRequest):
        body (FeedbackItemRequest):
        body (FeedbackItemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeedbackItem | PaginatedFeedbackItemListList]
    """

    kwargs = _get_kwargs(
        body=body,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: FeedbackItemRequest | FeedbackItemRequest | FeedbackItemRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> FeedbackItem | PaginatedFeedbackItemListList | None:
    """List or create feedback items

     AUTHENTICATED: List the feedback items you own or that belong to your organizations, or create a new
    one. Created items are always owned by the authenticated user.

    Args:
        page (int | Unset):
        body (FeedbackItemRequest):
        body (FeedbackItemRequest):
        body (FeedbackItemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeedbackItem | PaginatedFeedbackItemListList
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            page=page,
        )
    ).parsed
