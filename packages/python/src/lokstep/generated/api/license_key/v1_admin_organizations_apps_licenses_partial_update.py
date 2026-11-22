from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.license_key import LicenseKey
from ...models.patched_license_key_request import PatchedLicenseKeyRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    key: str,
    *,
    body: PatchedLicenseKeyRequest
    | PatchedLicenseKeyRequest
    | PatchedLicenseKeyRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/licenses/{key}/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
            key=quote(str(key), safe=""),
        ),
    }

    if isinstance(body, PatchedLicenseKeyRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PatchedLicenseKeyRequest):
        if not isinstance(body, Unset):
            _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, PatchedLicenseKeyRequest):
        if not isinstance(body, Unset):
            _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> LicenseKey | None:
    if response.status_code == 200:
        response_200 = LicenseKey.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[LicenseKey]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: UUID,
    app_id: UUID,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedLicenseKeyRequest
    | PatchedLicenseKeyRequest
    | PatchedLicenseKeyRequest
    | Unset = UNSET,
) -> Response[LicenseKey]:
    """Retrieve, update, or delete a license key (admin only)

     ADMIN ONLY: Retrieve, update, or delete a license key within the selected application. Admins may
    clear activation records with 'clear_activations': true and optional 'activation_machine_ids': [..].

    Args:
        organization_id (UUID):
        app_id (UUID):
        key (str):
        body (PatchedLicenseKeyRequest | Unset):
        body (PatchedLicenseKeyRequest | Unset):
        body (PatchedLicenseKeyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LicenseKey]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        key=key,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: UUID,
    app_id: UUID,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedLicenseKeyRequest
    | PatchedLicenseKeyRequest
    | PatchedLicenseKeyRequest
    | Unset = UNSET,
) -> LicenseKey | None:
    """Retrieve, update, or delete a license key (admin only)

     ADMIN ONLY: Retrieve, update, or delete a license key within the selected application. Admins may
    clear activation records with 'clear_activations': true and optional 'activation_machine_ids': [..].

    Args:
        organization_id (UUID):
        app_id (UUID):
        key (str):
        body (PatchedLicenseKeyRequest | Unset):
        body (PatchedLicenseKeyRequest | Unset):
        body (PatchedLicenseKeyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LicenseKey
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        key=key,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedLicenseKeyRequest
    | PatchedLicenseKeyRequest
    | PatchedLicenseKeyRequest
    | Unset = UNSET,
) -> Response[LicenseKey]:
    """Retrieve, update, or delete a license key (admin only)

     ADMIN ONLY: Retrieve, update, or delete a license key within the selected application. Admins may
    clear activation records with 'clear_activations': true and optional 'activation_machine_ids': [..].

    Args:
        organization_id (UUID):
        app_id (UUID):
        key (str):
        body (PatchedLicenseKeyRequest | Unset):
        body (PatchedLicenseKeyRequest | Unset):
        body (PatchedLicenseKeyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LicenseKey]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        key=key,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedLicenseKeyRequest
    | PatchedLicenseKeyRequest
    | PatchedLicenseKeyRequest
    | Unset = UNSET,
) -> LicenseKey | None:
    """Retrieve, update, or delete a license key (admin only)

     ADMIN ONLY: Retrieve, update, or delete a license key within the selected application. Admins may
    clear activation records with 'clear_activations': true and optional 'activation_machine_ids': [..].

    Args:
        organization_id (UUID):
        app_id (UUID):
        key (str):
        body (PatchedLicenseKeyRequest | Unset):
        body (PatchedLicenseKeyRequest | Unset):
        body (PatchedLicenseKeyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LicenseKey
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            key=key,
            client=client,
            body=body,
        )
    ).parsed
