from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.terms_accept_request import TermsAcceptRequest
from ...models.terms_status import TermsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: TermsAcceptRequest | TermsAcceptRequest | TermsAcceptRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/terms/accept/",
    }

    if isinstance(body, TermsAcceptRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | TermsStatus | None:
    if response.status_code == 200:
        response_200 = TermsStatus.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | TermsStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TermsAcceptRequest | TermsAcceptRequest | TermsAcceptRequest | Unset = UNSET,
) -> Response[Any | TermsStatus]:
    """Accept the current terms

     Records who accepted which version, when, and for which app. The record can't be changed. Licenses
    that waited only for this become usable and their keys are emailed. The answer shows what is left to
    accept. API keys are refused, because a person has to accept.

    Args:
        body (TermsAcceptRequest): The two confirmations and the version they are about.
        body (TermsAcceptRequest): The two confirmations and the version they are about.
        body (TermsAcceptRequest): The two confirmations and the version they are about.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TermsStatus]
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
    body: TermsAcceptRequest | TermsAcceptRequest | TermsAcceptRequest | Unset = UNSET,
) -> Any | TermsStatus | None:
    """Accept the current terms

     Records who accepted which version, when, and for which app. The record can't be changed. Licenses
    that waited only for this become usable and their keys are emailed. The answer shows what is left to
    accept. API keys are refused, because a person has to accept.

    Args:
        body (TermsAcceptRequest): The two confirmations and the version they are about.
        body (TermsAcceptRequest): The two confirmations and the version they are about.
        body (TermsAcceptRequest): The two confirmations and the version they are about.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TermsStatus
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TermsAcceptRequest | TermsAcceptRequest | TermsAcceptRequest | Unset = UNSET,
) -> Response[Any | TermsStatus]:
    """Accept the current terms

     Records who accepted which version, when, and for which app. The record can't be changed. Licenses
    that waited only for this become usable and their keys are emailed. The answer shows what is left to
    accept. API keys are refused, because a person has to accept.

    Args:
        body (TermsAcceptRequest): The two confirmations and the version they are about.
        body (TermsAcceptRequest): The two confirmations and the version they are about.
        body (TermsAcceptRequest): The two confirmations and the version they are about.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TermsStatus]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: TermsAcceptRequest | TermsAcceptRequest | TermsAcceptRequest | Unset = UNSET,
) -> Any | TermsStatus | None:
    """Accept the current terms

     Records who accepted which version, when, and for which app. The record can't be changed. Licenses
    that waited only for this become usable and their keys are emailed. The answer shows what is left to
    accept. API keys are refused, because a person has to accept.

    Args:
        body (TermsAcceptRequest): The two confirmations and the version they are about.
        body (TermsAcceptRequest): The two confirmations and the version they are about.
        body (TermsAcceptRequest): The two confirmations and the version they are about.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TermsStatus
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
