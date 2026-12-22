from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.feedback_item import FeedbackItem
from ...models.feedback_item_request import FeedbackItemRequest
from ...types import UNSET, Response, Unset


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

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> FeedbackItem | None:
    if response.status_code == 201:
        response_201 = FeedbackItem.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[FeedbackItem]:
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
) -> Response[FeedbackItem]:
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
        Response[FeedbackItem]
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
) -> FeedbackItem | None:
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
        FeedbackItem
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
) -> Response[FeedbackItem]:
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
        Response[FeedbackItem]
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
) -> FeedbackItem | None:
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
        FeedbackItem
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            page=page,
        )
    ).parsed
