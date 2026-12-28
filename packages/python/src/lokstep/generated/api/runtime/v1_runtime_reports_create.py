from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.runtime_report_request_request import RuntimeReportRequestRequest
from ...models.runtime_report_response import RuntimeReportResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RuntimeReportRequestRequest
    | RuntimeReportRequestRequest
    | RuntimeReportRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runtime/reports/",
    }

    if isinstance(body, RuntimeReportRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | RuntimeReportResponse | None:
    if response.status_code == 201:
        response_201 = RuntimeReportResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | RuntimeReportResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RuntimeReportRequestRequest
    | RuntimeReportRequestRequest
    | RuntimeReportRequestRequest
    | Unset = UNSET,
) -> Response[Any | RuntimeReportResponse]:
    """Send a report with a license key

     For an app server whose only credential is the installation's license key. Creates a feedback item,
    a feature request or an unapproved testimonial for the license's app. Nothing opens a GitHub issue
    on arrival. An unknown, inactive, expired or revoked key answers 403 `LICENSE_INVALID` (no detail on
    which).

    Args:
        body (RuntimeReportRequestRequest):
        body (RuntimeReportRequestRequest):
        body (RuntimeReportRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RuntimeReportResponse]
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
    body: RuntimeReportRequestRequest
    | RuntimeReportRequestRequest
    | RuntimeReportRequestRequest
    | Unset = UNSET,
) -> Any | RuntimeReportResponse | None:
    """Send a report with a license key

     For an app server whose only credential is the installation's license key. Creates a feedback item,
    a feature request or an unapproved testimonial for the license's app. Nothing opens a GitHub issue
    on arrival. An unknown, inactive, expired or revoked key answers 403 `LICENSE_INVALID` (no detail on
    which).

    Args:
        body (RuntimeReportRequestRequest):
        body (RuntimeReportRequestRequest):
        body (RuntimeReportRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RuntimeReportResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RuntimeReportRequestRequest
    | RuntimeReportRequestRequest
    | RuntimeReportRequestRequest
    | Unset = UNSET,
) -> Response[Any | RuntimeReportResponse]:
    """Send a report with a license key

     For an app server whose only credential is the installation's license key. Creates a feedback item,
    a feature request or an unapproved testimonial for the license's app. Nothing opens a GitHub issue
    on arrival. An unknown, inactive, expired or revoked key answers 403 `LICENSE_INVALID` (no detail on
    which).

    Args:
        body (RuntimeReportRequestRequest):
        body (RuntimeReportRequestRequest):
        body (RuntimeReportRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RuntimeReportResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: RuntimeReportRequestRequest
    | RuntimeReportRequestRequest
    | RuntimeReportRequestRequest
    | Unset = UNSET,
) -> Any | RuntimeReportResponse | None:
    """Send a report with a license key

     For an app server whose only credential is the installation's license key. Creates a feedback item,
    a feature request or an unapproved testimonial for the license's app. Nothing opens a GitHub issue
    on arrival. An unknown, inactive, expired or revoked key answers 403 `LICENSE_INVALID` (no detail on
    which).

    Args:
        body (RuntimeReportRequestRequest):
        body (RuntimeReportRequestRequest):
        body (RuntimeReportRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RuntimeReportResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
