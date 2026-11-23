from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.feature_request import FeatureRequest
from ...models.feature_request_request import FeatureRequestRequest
from ...models.paginated_feature_request_list_list import PaginatedFeatureRequestListList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: FeatureRequestRequest | FeatureRequestRequest | FeatureRequestRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/feature-requests/",
        "params": params,
    }

    if isinstance(body, FeatureRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, FeatureRequestRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, FeatureRequestRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> FeatureRequest | PaginatedFeatureRequestListList | None:
    if response.status_code == 200:
        response_200 = PaginatedFeatureRequestListList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = FeatureRequest.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[FeatureRequest | PaginatedFeatureRequestListList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: FeatureRequestRequest | FeatureRequestRequest | FeatureRequestRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[FeatureRequest | PaginatedFeatureRequestListList]:
    """List or create feature requests

     AUTHENTICATED: List the feature requests you own or that belong to your organizations, or create a
    new one. Created requests are always owned by the authenticated user.

    Args:
        page (int | Unset):
        body (FeatureRequestRequest):
        body (FeatureRequestRequest):
        body (FeatureRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeatureRequest | PaginatedFeatureRequestListList]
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
    body: FeatureRequestRequest | FeatureRequestRequest | FeatureRequestRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> FeatureRequest | PaginatedFeatureRequestListList | None:
    """List or create feature requests

     AUTHENTICATED: List the feature requests you own or that belong to your organizations, or create a
    new one. Created requests are always owned by the authenticated user.

    Args:
        page (int | Unset):
        body (FeatureRequestRequest):
        body (FeatureRequestRequest):
        body (FeatureRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeatureRequest | PaginatedFeatureRequestListList
    """

    return sync_detailed(
        client=client,
        body=body,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: FeatureRequestRequest | FeatureRequestRequest | FeatureRequestRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[FeatureRequest | PaginatedFeatureRequestListList]:
    """List or create feature requests

     AUTHENTICATED: List the feature requests you own or that belong to your organizations, or create a
    new one. Created requests are always owned by the authenticated user.

    Args:
        page (int | Unset):
        body (FeatureRequestRequest):
        body (FeatureRequestRequest):
        body (FeatureRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeatureRequest | PaginatedFeatureRequestListList]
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
    body: FeatureRequestRequest | FeatureRequestRequest | FeatureRequestRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> FeatureRequest | PaginatedFeatureRequestListList | None:
    """List or create feature requests

     AUTHENTICATED: List the feature requests you own or that belong to your organizations, or create a
    new one. Created requests are always owned by the authenticated user.

    Args:
        page (int | Unset):
        body (FeatureRequestRequest):
        body (FeatureRequestRequest):
        body (FeatureRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeatureRequest | PaginatedFeatureRequestListList
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            page=page,
        )
    ).parsed
