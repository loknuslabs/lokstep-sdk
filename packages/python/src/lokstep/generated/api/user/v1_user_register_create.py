from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.register_user_request import RegisterUserRequest
from ...models.registration_accepted import RegistrationAccepted
from ...models.registration_closed import RegistrationClosed
from ...models.user import User
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RegisterUserRequest | RegisterUserRequest | RegisterUserRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/user/register/",
    }

    if isinstance(body, RegisterUserRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | RegistrationAccepted | RegistrationClosed | User | None:
    if response.status_code == 201:
        response_201 = User.from_dict(response.json())

        return response_201

    if response.status_code == 202:
        response_202 = RegistrationAccepted.from_dict(response.json())

        return response_202

    if response.status_code == 403:
        response_403 = RegistrationClosed.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | RegistrationAccepted | RegistrationClosed | User]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RegisterUserRequest | RegisterUserRequest | RegisterUserRequest | Unset = UNSET,
) -> Response[Any | RegistrationAccepted | RegistrationClosed | User]:
    """Register user

     Register a user. Anonymous callers always receive 202 with the same message, whether or not the
    address already has an account; a confirmation (or notice) is sent by email. Staff creating an
    account on someone's behalf receive 201 with the created user. Pass `app` to register for a specific
    application. A private application returns 403 with code `registration_closed`. A beta application
    only registers callers who also send the `invitation_token` from their invitation email; everyone
    else receives the same 202 as a successful registration and nothing is created. Omitting `app` is
    the unchanged platform signup. Send `terms` when the person accepted the current terms on the form.
    It is recorded together with the account, and only when an account is created.

    Args:
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RegistrationAccepted | RegistrationClosed | User]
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
    body: RegisterUserRequest | RegisterUserRequest | RegisterUserRequest | Unset = UNSET,
) -> Any | RegistrationAccepted | RegistrationClosed | User | None:
    """Register user

     Register a user. Anonymous callers always receive 202 with the same message, whether or not the
    address already has an account; a confirmation (or notice) is sent by email. Staff creating an
    account on someone's behalf receive 201 with the created user. Pass `app` to register for a specific
    application. A private application returns 403 with code `registration_closed`. A beta application
    only registers callers who also send the `invitation_token` from their invitation email; everyone
    else receives the same 202 as a successful registration and nothing is created. Omitting `app` is
    the unchanged platform signup. Send `terms` when the person accepted the current terms on the form.
    It is recorded together with the account, and only when an account is created.

    Args:
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RegistrationAccepted | RegistrationClosed | User
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RegisterUserRequest | RegisterUserRequest | RegisterUserRequest | Unset = UNSET,
) -> Response[Any | RegistrationAccepted | RegistrationClosed | User]:
    """Register user

     Register a user. Anonymous callers always receive 202 with the same message, whether or not the
    address already has an account; a confirmation (or notice) is sent by email. Staff creating an
    account on someone's behalf receive 201 with the created user. Pass `app` to register for a specific
    application. A private application returns 403 with code `registration_closed`. A beta application
    only registers callers who also send the `invitation_token` from their invitation email; everyone
    else receives the same 202 as a successful registration and nothing is created. Omitting `app` is
    the unchanged platform signup. Send `terms` when the person accepted the current terms on the form.
    It is recorded together with the account, and only when an account is created.

    Args:
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RegistrationAccepted | RegistrationClosed | User]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: RegisterUserRequest | RegisterUserRequest | RegisterUserRequest | Unset = UNSET,
) -> Any | RegistrationAccepted | RegistrationClosed | User | None:
    """Register user

     Register a user. Anonymous callers always receive 202 with the same message, whether or not the
    address already has an account; a confirmation (or notice) is sent by email. Staff creating an
    account on someone's behalf receive 201 with the created user. Pass `app` to register for a specific
    application. A private application returns 403 with code `registration_closed`. A beta application
    only registers callers who also send the `invitation_token` from their invitation email; everyone
    else receives the same 202 as a successful registration and nothing is created. Omitting `app` is
    the unchanged platform signup. Send `terms` when the person accepted the current terms on the form.
    It is recorded together with the account, and only when an account is created.

    Args:
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.
        body (RegisterUserRequest): Registration payload. ``app`` and ``invitation_token`` feed
            the registration gate; ``terms`` is recorded apart.

            None of the three is stored on the account.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RegistrationAccepted | RegistrationClosed | User
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
