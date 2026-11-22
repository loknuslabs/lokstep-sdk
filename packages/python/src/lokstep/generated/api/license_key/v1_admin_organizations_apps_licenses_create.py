from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.license_key import LicenseKey
from ...models.license_key_request import LicenseKeyRequest
from ...models.paginated_license_key_list import PaginatedLicenseKeyList
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    *,
    body: LicenseKeyRequest | LicenseKeyRequest | LicenseKeyRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/licenses/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    if isinstance(body, LicenseKeyRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, LicenseKeyRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, LicenseKeyRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> LicenseKey | PaginatedLicenseKeyList | None:
    if response.status_code == 200:
        response_200 = PaginatedLicenseKeyList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = LicenseKey.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[LicenseKey | PaginatedLicenseKeyList]:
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
    body: LicenseKeyRequest | LicenseKeyRequest | LicenseKeyRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[LicenseKey | PaginatedLicenseKeyList]:
    """List or create license keys (admin only)

     ADMIN ONLY: List or create license keys for the selected application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        page (int | Unset):
        body (LicenseKeyRequest):
        body (LicenseKeyRequest):
        body (LicenseKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LicenseKey | PaginatedLicenseKeyList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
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
    body: LicenseKeyRequest | LicenseKeyRequest | LicenseKeyRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> LicenseKey | PaginatedLicenseKeyList | None:
    """List or create license keys (admin only)

     ADMIN ONLY: List or create license keys for the selected application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        page (int | Unset):
        body (LicenseKeyRequest):
        body (LicenseKeyRequest):
        body (LicenseKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LicenseKey | PaginatedLicenseKeyList
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
        body=body,
        page=page,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: LicenseKeyRequest | LicenseKeyRequest | LicenseKeyRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[LicenseKey | PaginatedLicenseKeyList]:
    """List or create license keys (admin only)

     ADMIN ONLY: List or create license keys for the selected application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        page (int | Unset):
        body (LicenseKeyRequest):
        body (LicenseKeyRequest):
        body (LicenseKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LicenseKey | PaginatedLicenseKeyList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        body=body,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: LicenseKeyRequest | LicenseKeyRequest | LicenseKeyRequest | Unset = UNSET,
    page: int | Unset = UNSET,
) -> LicenseKey | PaginatedLicenseKeyList | None:
    """List or create license keys (admin only)

     ADMIN ONLY: List or create license keys for the selected application.

    Args:
        organization_id (UUID):
        app_id (UUID):
        page (int | Unset):
        body (LicenseKeyRequest):
        body (LicenseKeyRequest):
        body (LicenseKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LicenseKey | PaginatedLicenseKeyList
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
            body=body,
            page=page,
        )
    ).parsed
