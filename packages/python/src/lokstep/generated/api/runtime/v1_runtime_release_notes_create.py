from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.runtime_release_notes_response import RuntimeReleaseNotesResponse
from ...models.runtime_version_check_request_request import RuntimeVersionCheckRequestRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runtime/release-notes/",
    }

    if isinstance(body, RuntimeVersionCheckRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | RuntimeReleaseNotesResponse | None:
    if response.status_code == 200:
        response_200 = RuntimeReleaseNotesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | RuntimeReleaseNotesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | Unset = UNSET,
) -> Response[Any | RuntimeReleaseNotesResponse]:
    """Release notes of a build and of newer ones

     Called anonymously by apps to show "What's new". Browsers may call it from any origin, without
    credentials. `newer` holds up to 10 builds, newest first, by the same rules as the update check. An
    unknown, unregistered, unsigned or revoked `build_id` answers 404 `BUILD_IDENTITY_INVALID`. Notes
    are plain text or Markdown written by the publisher: escape them before showing them.

    Args:
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RuntimeReleaseNotesResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | Unset = UNSET,
) -> Any | RuntimeReleaseNotesResponse | None:
    """Release notes of a build and of newer ones

     Called anonymously by apps to show "What's new". Browsers may call it from any origin, without
    credentials. `newer` holds up to 10 builds, newest first, by the same rules as the update check. An
    unknown, unregistered, unsigned or revoked `build_id` answers 404 `BUILD_IDENTITY_INVALID`. Notes
    are plain text or Markdown written by the publisher: escape them before showing them.

    Args:
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RuntimeReleaseNotesResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | Unset = UNSET,
) -> Response[Any | RuntimeReleaseNotesResponse]:
    """Release notes of a build and of newer ones

     Called anonymously by apps to show "What's new". Browsers may call it from any origin, without
    credentials. `newer` holds up to 10 builds, newest first, by the same rules as the update check. An
    unknown, unregistered, unsigned or revoked `build_id` answers 404 `BUILD_IDENTITY_INVALID`. Notes
    are plain text or Markdown written by the publisher: escape them before showing them.

    Args:
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RuntimeReleaseNotesResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | RuntimeVersionCheckRequestRequest
    | Unset = UNSET,
) -> Any | RuntimeReleaseNotesResponse | None:
    """Release notes of a build and of newer ones

     Called anonymously by apps to show "What's new". Browsers may call it from any origin, without
    credentials. `newer` holds up to 10 builds, newest first, by the same rules as the update check. An
    unknown, unregistered, unsigned or revoked `build_id` answers 404 `BUILD_IDENTITY_INVALID`. Notes
    are plain text or Markdown written by the publisher: escape them before showing them.

    Args:
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):
        body (RuntimeVersionCheckRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RuntimeReleaseNotesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
