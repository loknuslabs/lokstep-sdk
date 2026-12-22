from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.finalize_build_request_request import FinalizeBuildRequestRequest
from ...models.finalize_build_response import FinalizeBuildResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: FinalizeBuildRequestRequest
    | FinalizeBuildRequestRequest
    | FinalizeBuildRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/ci/builds/{id}/finalize/".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, FinalizeBuildRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | FinalizeBuildResponse | None:
    if response.status_code == 200:
        response_200 = FinalizeBuildResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | FinalizeBuildResponse]:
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
    body: FinalizeBuildRequestRequest
    | FinalizeBuildRequestRequest
    | FinalizeBuildRequestRequest
    | Unset = UNSET,
) -> Response[Any | FinalizeBuildResponse]:
    """Finalize a CI build: sign the digest of the checksum manifest CI built

     A route on one build (``<uuid:pk>``). The build's app is the app the CI credential must be trusted
    for.

    Args:
        id (UUID):
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FinalizeBuildResponse]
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
    body: FinalizeBuildRequestRequest
    | FinalizeBuildRequestRequest
    | FinalizeBuildRequestRequest
    | Unset = UNSET,
) -> Any | FinalizeBuildResponse | None:
    """Finalize a CI build: sign the digest of the checksum manifest CI built

     A route on one build (``<uuid:pk>``). The build's app is the app the CI credential must be trusted
    for.

    Args:
        id (UUID):
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FinalizeBuildResponse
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
    body: FinalizeBuildRequestRequest
    | FinalizeBuildRequestRequest
    | FinalizeBuildRequestRequest
    | Unset = UNSET,
) -> Response[Any | FinalizeBuildResponse]:
    """Finalize a CI build: sign the digest of the checksum manifest CI built

     A route on one build (``<uuid:pk>``). The build's app is the app the CI credential must be trusted
    for.

    Args:
        id (UUID):
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FinalizeBuildResponse]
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
    body: FinalizeBuildRequestRequest
    | FinalizeBuildRequestRequest
    | FinalizeBuildRequestRequest
    | Unset = UNSET,
) -> Any | FinalizeBuildResponse | None:
    """Finalize a CI build: sign the digest of the checksum manifest CI built

     A route on one build (``<uuid:pk>``). The build's app is the app the CI credential must be trusted
    for.

    Args:
        id (UUID):
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.
        body (FinalizeBuildRequestRequest): CI builds ``checksums.json`` (schema 2) itself and
            sends only its digest; LokSTEP signs a statement naming it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FinalizeBuildResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
