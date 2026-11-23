from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.email_verification_confirm_request import EmailVerificationConfirmRequest
from ...models.email_verification_status import EmailVerificationStatus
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
) -> Any | EmailVerificationStatus | None:
    if response.status_code == 200:
        response_200 = EmailVerificationStatus.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | EmailVerificationStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | Unset = UNSET,
) -> Response[Any | EmailVerificationStatus]:
    """Confirm an email address

     Confirm the address from the link in the verification email. Pending application invitations for the
    address are applied once it is verified.

    Args:
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EmailVerificationStatus]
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
    body: EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | Unset = UNSET,
) -> Any | EmailVerificationStatus | None:
    """Confirm an email address

     Confirm the address from the link in the verification email. Pending application invitations for the
    address are applied once it is verified.

    Args:
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EmailVerificationStatus
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | Unset = UNSET,
) -> Response[Any | EmailVerificationStatus]:
    """Confirm an email address

     Confirm the address from the link in the verification email. Pending application invitations for the
    address are applied once it is verified.

    Args:
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EmailVerificationStatus]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | EmailVerificationConfirmRequest
    | Unset = UNSET,
) -> Any | EmailVerificationStatus | None:
    """Confirm an email address

     Confirm the address from the link in the verification email. Pending application invitations for the
    address are applied once it is verified.

    Args:
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):
        body (EmailVerificationConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EmailVerificationStatus
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
