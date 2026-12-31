from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.installer_release_request_request import InstallerReleaseRequestRequest
from ...models.installer_release_response import InstallerReleaseResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: InstallerReleaseRequestRequest
    | InstallerReleaseRequestRequest
    | InstallerReleaseRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runtime/license/release/",
    }

    if isinstance(body, InstallerReleaseRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | InstallerReleaseResponse | None:
    if response.status_code == 200:
        response_200 = InstallerReleaseResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | InstallerReleaseResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: InstallerReleaseRequestRequest
    | InstallerReleaseRequestRequest
    | InstallerReleaseRequestRequest
    | Unset = UNSET,
) -> Response[Any | InstallerReleaseResponse]:
    """Give a machine's place back

     For uninstall scripts, once the app has stopped and its data is about to be deleted. The key can
    then be used on another machine. Repeating it is fine: `released` is then 0. A machine that an
    administrator deactivated answers 403 `LICENSE_REVOKED` and stays that way. Limited per key and day.

    Args:
        body (InstallerReleaseRequestRequest):
        body (InstallerReleaseRequestRequest):
        body (InstallerReleaseRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InstallerReleaseResponse]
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
    body: InstallerReleaseRequestRequest
    | InstallerReleaseRequestRequest
    | InstallerReleaseRequestRequest
    | Unset = UNSET,
) -> Any | InstallerReleaseResponse | None:
    """Give a machine's place back

     For uninstall scripts, once the app has stopped and its data is about to be deleted. The key can
    then be used on another machine. Repeating it is fine: `released` is then 0. A machine that an
    administrator deactivated answers 403 `LICENSE_REVOKED` and stays that way. Limited per key and day.

    Args:
        body (InstallerReleaseRequestRequest):
        body (InstallerReleaseRequestRequest):
        body (InstallerReleaseRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InstallerReleaseResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: InstallerReleaseRequestRequest
    | InstallerReleaseRequestRequest
    | InstallerReleaseRequestRequest
    | Unset = UNSET,
) -> Response[Any | InstallerReleaseResponse]:
    """Give a machine's place back

     For uninstall scripts, once the app has stopped and its data is about to be deleted. The key can
    then be used on another machine. Repeating it is fine: `released` is then 0. A machine that an
    administrator deactivated answers 403 `LICENSE_REVOKED` and stays that way. Limited per key and day.

    Args:
        body (InstallerReleaseRequestRequest):
        body (InstallerReleaseRequestRequest):
        body (InstallerReleaseRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InstallerReleaseResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: InstallerReleaseRequestRequest
    | InstallerReleaseRequestRequest
    | InstallerReleaseRequestRequest
    | Unset = UNSET,
) -> Any | InstallerReleaseResponse | None:
    """Give a machine's place back

     For uninstall scripts, once the app has stopped and its data is about to be deleted. The key can
    then be used on another machine. Repeating it is fine: `released` is then 0. A machine that an
    administrator deactivated answers 403 `LICENSE_REVOKED` and stays that way. Limited per key and day.

    Args:
        body (InstallerReleaseRequestRequest):
        body (InstallerReleaseRequestRequest):
        body (InstallerReleaseRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InstallerReleaseResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
