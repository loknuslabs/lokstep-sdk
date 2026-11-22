from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.password_reset_validate_request import PasswordResetValidateRequest
from typing import cast


def _get_kwargs(
    *,
    body: PasswordResetValidateRequest
    | PasswordResetValidateRequest
    | PasswordResetValidateRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/user/password/reset/validate/",
    }

    if isinstance(body, PasswordResetValidateRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PasswordResetValidateRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, PasswordResetValidateRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | None:
    if response.status_code == 200:
        return None

    if response.status_code == 400:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PasswordResetValidateRequest
    | PasswordResetValidateRequest
    | PasswordResetValidateRequest
    | Unset = UNSET,
) -> Response[Any]:
    """Validate password reset token

     Validate a password reset token and uid. This endpoint allows the frontend to check if the reset
    link is valid before showing the password reset form.

    Args:
        body (PasswordResetValidateRequest): Serializer for password reset token validation.
        body (PasswordResetValidateRequest): Serializer for password reset token validation.
        body (PasswordResetValidateRequest): Serializer for password reset token validation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PasswordResetValidateRequest
    | PasswordResetValidateRequest
    | PasswordResetValidateRequest
    | Unset = UNSET,
) -> Response[Any]:
    """Validate password reset token

     Validate a password reset token and uid. This endpoint allows the frontend to check if the reset
    link is valid before showing the password reset form.

    Args:
        body (PasswordResetValidateRequest): Serializer for password reset token validation.
        body (PasswordResetValidateRequest): Serializer for password reset token validation.
        body (PasswordResetValidateRequest): Serializer for password reset token validation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
