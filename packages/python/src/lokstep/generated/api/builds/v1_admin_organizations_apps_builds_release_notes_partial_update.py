from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.build import Build
from ...models.patched_build_release_notes_update_request import (
    PatchedBuildReleaseNotesUpdateRequest,
)
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    *,
    body: PatchedBuildReleaseNotesUpdateRequest
    | PatchedBuildReleaseNotesUpdateRequest
    | PatchedBuildReleaseNotesUpdateRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/builds/release-notes/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
    }

    if isinstance(body, PatchedBuildReleaseNotesUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | list[Build] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Build.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[Any | list[Build]]:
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
    body: PatchedBuildReleaseNotesUpdateRequest
    | PatchedBuildReleaseNotesUpdateRequest
    | PatchedBuildReleaseNotesUpdateRequest
    | Unset = UNSET,
) -> Response[Any | list[Build]]:
    """Update release notes by version (admin only)

     ADMIN ONLY: Update the release notes of every build in the selected application that matches the
    version number and component. Pass `track` to limit the update to one release track.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[Build]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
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
    body: PatchedBuildReleaseNotesUpdateRequest
    | PatchedBuildReleaseNotesUpdateRequest
    | PatchedBuildReleaseNotesUpdateRequest
    | Unset = UNSET,
) -> Any | list[Build] | None:
    """Update release notes by version (admin only)

     ADMIN ONLY: Update the release notes of every build in the selected application that matches the
    version number and component. Pass `track` to limit the update to one release track.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[Build]
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBuildReleaseNotesUpdateRequest
    | PatchedBuildReleaseNotesUpdateRequest
    | PatchedBuildReleaseNotesUpdateRequest
    | Unset = UNSET,
) -> Response[Any | list[Build]]:
    """Update release notes by version (admin only)

     ADMIN ONLY: Update the release notes of every build in the selected application that matches the
    version number and component. Pass `track` to limit the update to one release track.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[Build]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedBuildReleaseNotesUpdateRequest
    | PatchedBuildReleaseNotesUpdateRequest
    | PatchedBuildReleaseNotesUpdateRequest
    | Unset = UNSET,
) -> Any | list[Build] | None:
    """Update release notes by version (admin only)

     ADMIN ONLY: Update the release notes of every build in the selected application that matches the
    version number and component. Pass `track` to limit the update to one release track.

    Args:
        organization_id (UUID):
        app_id (UUID):
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.
        body (PatchedBuildReleaseNotesUpdateRequest | Unset): Update the release notes of every
            build sharing a version and component within one app.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[Build]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
