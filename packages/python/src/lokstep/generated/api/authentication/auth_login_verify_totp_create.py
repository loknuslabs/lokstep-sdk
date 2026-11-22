from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.login_totp_verify_setup_request_request import LoginTotpVerifySetupRequestRequest
from ...models.staff_login_setup_complete_response import StaffLoginSetupCompleteResponse
from typing import cast


def _get_kwargs(
    *,
    body: LoginTotpVerifySetupRequestRequest
    | LoginTotpVerifySetupRequestRequest
    | LoginTotpVerifySetupRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/login/verify/totp",
    }

    if isinstance(body, LoginTotpVerifySetupRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, LoginTotpVerifySetupRequestRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, LoginTotpVerifySetupRequestRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | StaffLoginSetupCompleteResponse | None:
    if response.status_code == 200:
        response_200 = StaffLoginSetupCompleteResponse.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | StaffLoginSetupCompleteResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: LoginTotpVerifySetupRequestRequest
    | LoginTotpVerifySetupRequestRequest
    | LoginTotpVerifySetupRequestRequest
    | Unset = UNSET,
) -> Response[Any | StaffLoginSetupCompleteResponse]:
    """Complete TOTP setup during staff first login

    Args:
        body (LoginTotpVerifySetupRequestRequest):
        body (LoginTotpVerifySetupRequestRequest):
        body (LoginTotpVerifySetupRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | StaffLoginSetupCompleteResponse]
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
    body: LoginTotpVerifySetupRequestRequest
    | LoginTotpVerifySetupRequestRequest
    | LoginTotpVerifySetupRequestRequest
    | Unset = UNSET,
) -> Any | StaffLoginSetupCompleteResponse | None:
    """Complete TOTP setup during staff first login

    Args:
        body (LoginTotpVerifySetupRequestRequest):
        body (LoginTotpVerifySetupRequestRequest):
        body (LoginTotpVerifySetupRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | StaffLoginSetupCompleteResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: LoginTotpVerifySetupRequestRequest
    | LoginTotpVerifySetupRequestRequest
    | LoginTotpVerifySetupRequestRequest
    | Unset = UNSET,
) -> Response[Any | StaffLoginSetupCompleteResponse]:
    """Complete TOTP setup during staff first login

    Args:
        body (LoginTotpVerifySetupRequestRequest):
        body (LoginTotpVerifySetupRequestRequest):
        body (LoginTotpVerifySetupRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | StaffLoginSetupCompleteResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: LoginTotpVerifySetupRequestRequest
    | LoginTotpVerifySetupRequestRequest
    | LoginTotpVerifySetupRequestRequest
    | Unset = UNSET,
) -> Any | StaffLoginSetupCompleteResponse | None:
    """Complete TOTP setup during staff first login

    Args:
        body (LoginTotpVerifySetupRequestRequest):
        body (LoginTotpVerifySetupRequestRequest):
        body (LoginTotpVerifySetupRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | StaffLoginSetupCompleteResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
