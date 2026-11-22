from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.o_auth_provider_redirect import OAuthProviderRedirect
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    provider: str,
    *,
    callback_url: str | Unset = UNSET,
    next_: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["callback_url"] = callback_url

    params["next"] = next_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/auth/oauth/{provider}/login".format(
            provider=quote(str(provider), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | OAuthProviderRedirect | None:
    if response.status_code == 200:
        response_200 = OAuthProviderRedirect.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | OAuthProviderRedirect]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: str,
    *,
    client: AuthenticatedClient,
    callback_url: str | Unset = UNSET,
    next_: str | Unset = UNSET,
) -> Response[Any | OAuthProviderRedirect]:
    """OAuth redirect metadata for one provider

     Returns headless redirect metadata to start browser OAuth for Google/GitHub/etc. POST a form to
    `redirect_url` with `provider`, `callback_url`, `process=login`, and `csrfmiddlewaretoken`
    (synchronous form submit, not XHR). `callback_url` must pass allauth `is_safe_url` and, when set,
    `LOKDOWN_SOCIALAUTH_ALLOWED_CALLBACK_ORIGINS`. After OAuth completes, call `POST
    /api/auth/oauth/callback` from your SPA with session cookie and `X-CSRFToken` to receive JWTs.
    Social login does not require TOTP, backup codes, or passkey (including for staff).

    Args:
        provider (str):
        callback_url (str | Unset):
        next_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OAuthProviderRedirect]
    """

    kwargs = _get_kwargs(
        provider=provider,
        callback_url=callback_url,
        next_=next_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: str,
    *,
    client: AuthenticatedClient,
    callback_url: str | Unset = UNSET,
    next_: str | Unset = UNSET,
) -> Any | OAuthProviderRedirect | None:
    """OAuth redirect metadata for one provider

     Returns headless redirect metadata to start browser OAuth for Google/GitHub/etc. POST a form to
    `redirect_url` with `provider`, `callback_url`, `process=login`, and `csrfmiddlewaretoken`
    (synchronous form submit, not XHR). `callback_url` must pass allauth `is_safe_url` and, when set,
    `LOKDOWN_SOCIALAUTH_ALLOWED_CALLBACK_ORIGINS`. After OAuth completes, call `POST
    /api/auth/oauth/callback` from your SPA with session cookie and `X-CSRFToken` to receive JWTs.
    Social login does not require TOTP, backup codes, or passkey (including for staff).

    Args:
        provider (str):
        callback_url (str | Unset):
        next_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OAuthProviderRedirect
    """

    return sync_detailed(
        provider=provider,
        client=client,
        callback_url=callback_url,
        next_=next_,
    ).parsed


async def asyncio_detailed(
    provider: str,
    *,
    client: AuthenticatedClient,
    callback_url: str | Unset = UNSET,
    next_: str | Unset = UNSET,
) -> Response[Any | OAuthProviderRedirect]:
    """OAuth redirect metadata for one provider

     Returns headless redirect metadata to start browser OAuth for Google/GitHub/etc. POST a form to
    `redirect_url` with `provider`, `callback_url`, `process=login`, and `csrfmiddlewaretoken`
    (synchronous form submit, not XHR). `callback_url` must pass allauth `is_safe_url` and, when set,
    `LOKDOWN_SOCIALAUTH_ALLOWED_CALLBACK_ORIGINS`. After OAuth completes, call `POST
    /api/auth/oauth/callback` from your SPA with session cookie and `X-CSRFToken` to receive JWTs.
    Social login does not require TOTP, backup codes, or passkey (including for staff).

    Args:
        provider (str):
        callback_url (str | Unset):
        next_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OAuthProviderRedirect]
    """

    kwargs = _get_kwargs(
        provider=provider,
        callback_url=callback_url,
        next_=next_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: str,
    *,
    client: AuthenticatedClient,
    callback_url: str | Unset = UNSET,
    next_: str | Unset = UNSET,
) -> Any | OAuthProviderRedirect | None:
    """OAuth redirect metadata for one provider

     Returns headless redirect metadata to start browser OAuth for Google/GitHub/etc. POST a form to
    `redirect_url` with `provider`, `callback_url`, `process=login`, and `csrfmiddlewaretoken`
    (synchronous form submit, not XHR). `callback_url` must pass allauth `is_safe_url` and, when set,
    `LOKDOWN_SOCIALAUTH_ALLOWED_CALLBACK_ORIGINS`. After OAuth completes, call `POST
    /api/auth/oauth/callback` from your SPA with session cookie and `X-CSRFToken` to receive JWTs.
    Social login does not require TOTP, backup codes, or passkey (including for staff).

    Args:
        provider (str):
        callback_url (str | Unset):
        next_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OAuthProviderRedirect
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
            callback_url=callback_url,
            next_=next_,
        )
    ).parsed
