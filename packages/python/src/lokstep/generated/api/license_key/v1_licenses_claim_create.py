from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.license_claim_request import LicenseClaimRequest
from ...models.license_key import LicenseKey
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: LicenseClaimRequest | LicenseClaimRequest | LicenseClaimRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/licenses/claim/",
    }

    if isinstance(body, LicenseClaimRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | LicenseKey | None:
    if response.status_code == 200:
        response_200 = LicenseKey.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | LicenseKey]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: LicenseClaimRequest | LicenseClaimRequest | LicenseClaimRequest | Unset = UNSET,
) -> Response[Any | LicenseKey]:
    """Claim a license key

     Attach a license to your account with its key. The key must be unclaimed, and issued either to your
    email address or to nobody in particular. You must have accepted the current terms.

    Args:
        body (LicenseClaimRequest):
        body (LicenseClaimRequest):
        body (LicenseClaimRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LicenseKey]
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
    client: AuthenticatedClient | Client,
    body: LicenseClaimRequest | LicenseClaimRequest | LicenseClaimRequest | Unset = UNSET,
) -> Any | LicenseKey | None:
    """Claim a license key

     Attach a license to your account with its key. The key must be unclaimed, and issued either to your
    email address or to nobody in particular. You must have accepted the current terms.

    Args:
        body (LicenseClaimRequest):
        body (LicenseClaimRequest):
        body (LicenseClaimRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LicenseKey
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: LicenseClaimRequest | LicenseClaimRequest | LicenseClaimRequest | Unset = UNSET,
) -> Response[Any | LicenseKey]:
    """Claim a license key

     Attach a license to your account with its key. The key must be unclaimed, and issued either to your
    email address or to nobody in particular. You must have accepted the current terms.

    Args:
        body (LicenseClaimRequest):
        body (LicenseClaimRequest):
        body (LicenseClaimRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LicenseKey]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: LicenseClaimRequest | LicenseClaimRequest | LicenseClaimRequest | Unset = UNSET,
) -> Any | LicenseKey | None:
    """Claim a license key

     Attach a license to your account with its key. The key must be unclaimed, and issued either to your
    email address or to nobody in particular. You must have accepted the current terms.

    Args:
        body (LicenseClaimRequest):
        body (LicenseClaimRequest):
        body (LicenseClaimRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LicenseKey
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
