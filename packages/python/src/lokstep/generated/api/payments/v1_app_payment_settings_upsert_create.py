from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.app_payment_settings import AppPaymentSettings
from ...models.app_payment_settings_request import AppPaymentSettingsRequest
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: AppPaymentSettingsRequest
    | AppPaymentSettingsRequest
    | AppPaymentSettingsRequest
    | Unset = UNSET,
    app: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["app"] = app

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/app-payment-settings/upsert/",
        "params": params,
    }

    if isinstance(body, AppPaymentSettingsRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, AppPaymentSettingsRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, AppPaymentSettingsRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AppPaymentSettings | None:
    if response.status_code == 200:
        response_200 = AppPaymentSettings.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AppPaymentSettings]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AppPaymentSettingsRequest
    | AppPaymentSettingsRequest
    | AppPaymentSettingsRequest
    | Unset = UNSET,
    app: str | Unset = UNSET,
) -> Response[AppPaymentSettings]:
    """Create or replace app payment settings

    Args:
        app (str | Unset):
        body (AppPaymentSettingsRequest):
        body (AppPaymentSettingsRequest):
        body (AppPaymentSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppPaymentSettings]
    """

    kwargs = _get_kwargs(
        body=body,
        app=app,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AppPaymentSettingsRequest
    | AppPaymentSettingsRequest
    | AppPaymentSettingsRequest
    | Unset = UNSET,
    app: str | Unset = UNSET,
) -> AppPaymentSettings | None:
    """Create or replace app payment settings

    Args:
        app (str | Unset):
        body (AppPaymentSettingsRequest):
        body (AppPaymentSettingsRequest):
        body (AppPaymentSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppPaymentSettings
    """

    return sync_detailed(
        client=client,
        body=body,
        app=app,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AppPaymentSettingsRequest
    | AppPaymentSettingsRequest
    | AppPaymentSettingsRequest
    | Unset = UNSET,
    app: str | Unset = UNSET,
) -> Response[AppPaymentSettings]:
    """Create or replace app payment settings

    Args:
        app (str | Unset):
        body (AppPaymentSettingsRequest):
        body (AppPaymentSettingsRequest):
        body (AppPaymentSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppPaymentSettings]
    """

    kwargs = _get_kwargs(
        body=body,
        app=app,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AppPaymentSettingsRequest
    | AppPaymentSettingsRequest
    | AppPaymentSettingsRequest
    | Unset = UNSET,
    app: str | Unset = UNSET,
) -> AppPaymentSettings | None:
    """Create or replace app payment settings

    Args:
        app (str | Unset):
        body (AppPaymentSettingsRequest):
        body (AppPaymentSettingsRequest):
        body (AppPaymentSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppPaymentSettings
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            app=app,
        )
    ).parsed
