from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.email_confirmed import EmailConfirmed
from ...models.email_verification_confirm_request import EmailVerificationConfirmRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/user/email/verify/confirm/",
    }

    if isinstance(body, EmailVerificationConfirmRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | EmailConfirmed | None:
    if response.status_code == 200:
        response_200 = EmailConfirmed.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | EmailConfirmed]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | Unset = UNSET,
) -> Response[Any | EmailConfirmed]:
    """Confirm an email address

     Confirm the address from the link in the verification email, or in the email about a new address,
    which then replaces the current one. The person has to be signed in to the account the link was made
    for, because anyone can sign up with someone else's address. Pending application invitations and
    licenses for the address are handed over once it is verified. Someone who doesn't know the password
    can reset it instead, which confirms the address too.

    Args:
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EmailConfirmed]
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
    body: EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | Unset = UNSET,
) -> Any | EmailConfirmed | None:
    """Confirm an email address

     Confirm the address from the link in the verification email, or in the email about a new address,
    which then replaces the current one. The person has to be signed in to the account the link was made
    for, because anyone can sign up with someone else's address. Pending application invitations and
    licenses for the address are handed over once it is verified. Someone who doesn't know the password
    can reset it instead, which confirms the address too.

    Args:
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EmailConfirmed
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | Unset = UNSET,
) -> Response[Any | EmailConfirmed]:
    """Confirm an email address

     Confirm the address from the link in the verification email, or in the email about a new address,
    which then replaces the current one. The person has to be signed in to the account the link was made
    for, because anyone can sign up with someone else's address. Pending application invitations and
    licenses for the address are handed over once it is verified. Someone who doesn't know the password
    can reset it instead, which confirms the address too.

    Args:
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EmailConfirmed]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | Unset = UNSET,
) -> Any | EmailConfirmed | None:
    """Confirm an email address

     Confirm the address from the link in the verification email, or in the email about a new address,
    which then replaces the current one. The person has to be signed in to the account the link was made
    for, because anyone can sign up with someone else's address. Pending application invitations and
    licenses for the address are handed over once it is verified. Someone who doesn't know the password
    can reset it instead, which confirms the address too.

    Args:
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EmailConfirmed
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
