from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.login_session_request_request import LoginSessionRequestRequest
from ...models.passkey_setup_response import PasskeySetupResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: LoginSessionRequestRequest
    | LoginSessionRequestRequest
    | LoginSessionRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/login/setup/passkey",
    }

    if isinstance(body, LoginSessionRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | PasskeySetupResponse | None:
    if response.status_code == 200:
        response_200 = PasskeySetupResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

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
) -> Response[Any | PasskeySetupResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: LoginSessionRequestRequest
    | LoginSessionRequestRequest
    | LoginSessionRequestRequest
    | Unset = UNSET,
) -> Response[Any | PasskeySetupResponse]:
    """Begin passkey setup during staff first login

    Args:
        body (LoginSessionRequestRequest):
        body (LoginSessionRequestRequest):
        body (LoginSessionRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PasskeySetupResponse]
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
    body: LoginSessionRequestRequest
    | LoginSessionRequestRequest
    | LoginSessionRequestRequest
    | Unset = UNSET,
) -> Any | PasskeySetupResponse | None:
    """Begin passkey setup during staff first login

    Args:
        body (LoginSessionRequestRequest):
        body (LoginSessionRequestRequest):
        body (LoginSessionRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PasskeySetupResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: LoginSessionRequestRequest
    | LoginSessionRequestRequest
    | LoginSessionRequestRequest
    | Unset = UNSET,
) -> Response[Any | PasskeySetupResponse]:
    """Begin passkey setup during staff first login

    Args:
        body (LoginSessionRequestRequest):
        body (LoginSessionRequestRequest):
        body (LoginSessionRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PasskeySetupResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: LoginSessionRequestRequest
    | LoginSessionRequestRequest
    | LoginSessionRequestRequest
    | Unset = UNSET,
) -> Any | PasskeySetupResponse | None:
    """Begin passkey setup during staff first login

    Args:
        body (LoginSessionRequestRequest):
        body (LoginSessionRequestRequest):
        body (LoginSessionRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PasskeySetupResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
