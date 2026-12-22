from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_license_validation_event_list import PaginatedLicenseValidationEventList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: UUID,
    app_id: UUID,
    *,
    build: UUID | Unset = UNSET,
    license_last4: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_build: str | Unset = UNSET
    if not isinstance(build, Unset):
        json_build = str(build)
    params["build"] = json_build

    params["license_last4"] = license_last4

    params["outcome"] = outcome

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/organizations/{organization_id}/apps/{app_id}/license-validation-events/".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedLicenseValidationEventList | None:
    if response.status_code == 200:
        response_200 = PaginatedLicenseValidationEventList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedLicenseValidationEventList]:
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
    build: UUID | Unset = UNSET,
    license_last4: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedLicenseValidationEventList]:
    """List license validation calls (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        build (UUID | Unset):
        license_last4 (str | Unset):
        outcome (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedLicenseValidationEventList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        build=build,
        license_last4=license_last4,
        outcome=outcome,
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
    build: UUID | Unset = UNSET,
    license_last4: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedLicenseValidationEventList | None:
    """List license validation calls (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        build (UUID | Unset):
        license_last4 (str | Unset):
        outcome (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedLicenseValidationEventList
    """

    return sync_detailed(
        organization_id=organization_id,
        app_id=app_id,
        client=client,
        build=build,
        license_last4=license_last4,
        outcome=outcome,
        page=page,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    build: UUID | Unset = UNSET,
    license_last4: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[PaginatedLicenseValidationEventList]:
    """List license validation calls (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        build (UUID | Unset):
        license_last4 (str | Unset):
        outcome (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedLicenseValidationEventList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        app_id=app_id,
        build=build,
        license_last4=license_last4,
        outcome=outcome,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    build: UUID | Unset = UNSET,
    license_last4: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> PaginatedLicenseValidationEventList | None:
    """List license validation calls (admin only)

     Scope admin views to an organization and application from URL path kwargs.

    Args:
        organization_id (UUID):
        app_id (UUID):
        build (UUID | Unset):
        license_last4 (str | Unset):
        outcome (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedLicenseValidationEventList
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            app_id=app_id,
            client=client,
            build=build,
            license_last4=license_last4,
            outcome=outcome,
            page=page,
        )
    ).parsed
