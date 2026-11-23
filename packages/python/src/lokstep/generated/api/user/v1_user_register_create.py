from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.registration_accepted import RegistrationAccepted
from ...models.user import User
from ...models.user_request import UserRequest
from typing import cast


def _get_kwargs(
    *,
    body: UserRequest | UserRequest | UserRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/user/register/",
    }

    if isinstance(body, UserRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, UserRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, UserRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> RegistrationAccepted | User | None:
    if response.status_code == 201:
        response_201 = User.from_dict(response.json())

        return response_201

    if response.status_code == 202:
        response_202 = RegistrationAccepted.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[RegistrationAccepted | User]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UserRequest | UserRequest | UserRequest | Unset = UNSET,
) -> Response[RegistrationAccepted | User]:
    """Register user

     Register a user. Anonymous callers always receive 202 with the same message, whether or not the
    address already has an account; a confirmation (or notice) is sent by email. Staff creating an
    account on someone's behalf receive 201 with the created user.

    Args:
        body (UserRequest):
        body (UserRequest):
        body (UserRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RegistrationAccepted | User]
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
    body: UserRequest | UserRequest | UserRequest | Unset = UNSET,
) -> RegistrationAccepted | User | None:
    """Register user

     Register a user. Anonymous callers always receive 202 with the same message, whether or not the
    address already has an account; a confirmation (or notice) is sent by email. Staff creating an
    account on someone's behalf receive 201 with the created user.

    Args:
        body (UserRequest):
        body (UserRequest):
        body (UserRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RegistrationAccepted | User
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UserRequest | UserRequest | UserRequest | Unset = UNSET,
) -> Response[RegistrationAccepted | User]:
    """Register user

     Register a user. Anonymous callers always receive 202 with the same message, whether or not the
    address already has an account; a confirmation (or notice) is sent by email. Staff creating an
    account on someone's behalf receive 201 with the created user.

    Args:
        body (UserRequest):
        body (UserRequest):
        body (UserRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RegistrationAccepted | User]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UserRequest | UserRequest | UserRequest | Unset = UNSET,
) -> RegistrationAccepted | User | None:
    """Register user

     Register a user. Anonymous callers always receive 202 with the same message, whether or not the
    address already has an account; a confirmation (or notice) is sent by email. Staff creating an
    account on someone's behalf receive 201 with the created user.

    Args:
        body (UserRequest):
        body (UserRequest):
        body (UserRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RegistrationAccepted | User
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
