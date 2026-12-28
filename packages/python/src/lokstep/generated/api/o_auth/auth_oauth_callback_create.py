from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.o_auth_session_bridge_response import OAuthSessionBridgeResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/auth/oauth/callback",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | OAuthSessionBridgeResponse | None:
    if response.status_code == 200:
        response_200 = OAuthSessionBridgeResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | OAuthSessionBridgeResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | OAuthSessionBridgeResponse]:
    """Complete OAuth login (session to JWT)

     Primary SPA callback endpoint. Call after OAuth when the browser has a Django session cookie
    (`sessionid` on the API origin). Returns JSON only — JWT pair with `requires_2fa: false`. Social
    login does **not** require TOTP, backup codes, or passkey, including for staff when
    `ADMIN_2FA_REQUIRED` is True. A session that was signed in with a password instead gets the same
    answer as `POST /api/auth/login`, with a pending `session_id` when a second factor is needed.
    Authenticates via Django **session cookie** (`sessionid`), not Bearer JWT. Requires **POST** with
    CSRF protection (`X-CSRFToken` header or `csrfmiddlewaretoken` body field). Same-origin SPAs can
    proxy `/accounts/*` and `/api/*` through Vite (e.g. `http://localhost:5173`) so the cookie is set on
    one host. Cross-origin SPAs need `fetch(..., { credentials: 'include' })` plus
    `CSRF_TRUSTED_ORIGINS` / `CORS_ALLOW_CREDENTIALS`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OAuthSessionBridgeResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Any | OAuthSessionBridgeResponse | None:
    """Complete OAuth login (session to JWT)

     Primary SPA callback endpoint. Call after OAuth when the browser has a Django session cookie
    (`sessionid` on the API origin). Returns JSON only — JWT pair with `requires_2fa: false`. Social
    login does **not** require TOTP, backup codes, or passkey, including for staff when
    `ADMIN_2FA_REQUIRED` is True. A session that was signed in with a password instead gets the same
    answer as `POST /api/auth/login`, with a pending `session_id` when a second factor is needed.
    Authenticates via Django **session cookie** (`sessionid`), not Bearer JWT. Requires **POST** with
    CSRF protection (`X-CSRFToken` header or `csrfmiddlewaretoken` body field). Same-origin SPAs can
    proxy `/accounts/*` and `/api/*` through Vite (e.g. `http://localhost:5173`) so the cookie is set on
    one host. Cross-origin SPAs need `fetch(..., { credentials: 'include' })` plus
    `CSRF_TRUSTED_ORIGINS` / `CORS_ALLOW_CREDENTIALS`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OAuthSessionBridgeResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | OAuthSessionBridgeResponse]:
    """Complete OAuth login (session to JWT)

     Primary SPA callback endpoint. Call after OAuth when the browser has a Django session cookie
    (`sessionid` on the API origin). Returns JSON only — JWT pair with `requires_2fa: false`. Social
    login does **not** require TOTP, backup codes, or passkey, including for staff when
    `ADMIN_2FA_REQUIRED` is True. A session that was signed in with a password instead gets the same
    answer as `POST /api/auth/login`, with a pending `session_id` when a second factor is needed.
    Authenticates via Django **session cookie** (`sessionid`), not Bearer JWT. Requires **POST** with
    CSRF protection (`X-CSRFToken` header or `csrfmiddlewaretoken` body field). Same-origin SPAs can
    proxy `/accounts/*` and `/api/*` through Vite (e.g. `http://localhost:5173`) so the cookie is set on
    one host. Cross-origin SPAs need `fetch(..., { credentials: 'include' })` plus
    `CSRF_TRUSTED_ORIGINS` / `CORS_ALLOW_CREDENTIALS`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OAuthSessionBridgeResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Any | OAuthSessionBridgeResponse | None:
    """Complete OAuth login (session to JWT)

     Primary SPA callback endpoint. Call after OAuth when the browser has a Django session cookie
    (`sessionid` on the API origin). Returns JSON only — JWT pair with `requires_2fa: false`. Social
    login does **not** require TOTP, backup codes, or passkey, including for staff when
    `ADMIN_2FA_REQUIRED` is True. A session that was signed in with a password instead gets the same
    answer as `POST /api/auth/login`, with a pending `session_id` when a second factor is needed.
    Authenticates via Django **session cookie** (`sessionid`), not Bearer JWT. Requires **POST** with
    CSRF protection (`X-CSRFToken` header or `csrfmiddlewaretoken` body field). Same-origin SPAs can
    proxy `/accounts/*` and `/api/*` through Vite (e.g. `http://localhost:5173`) so the cookie is set on
    one host. Cross-origin SPAs need `fetch(..., { credentials: 'include' })` plus
    `CSRF_TRUSTED_ORIGINS` / `CORS_ALLOW_CREDENTIALS`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OAuthSessionBridgeResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
