from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.beta_tasks_publish_request import BetaTasksPublishRequest
from ...models.beta_tasks_publish_result import BetaTasksPublishResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BetaTasksPublishRequest
    | BetaTasksPublishRequest
    | BetaTasksPublishRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/beta-tasks/publish/",
    }

    if isinstance(body, BetaTasksPublishRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BetaTasksPublishResult | None:
    if response.status_code == 200:
        response_200 = BetaTasksPublishResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BetaTasksPublishResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTasksPublishRequest
    | BetaTasksPublishRequest
    | BetaTasksPublishRequest
    | Unset = UNSET,
) -> Response[BetaTasksPublishResult]:
    """Publish several beta tasks

     Publish the listed tasks of one app, or all its drafts. A task that can't be published doesn't stop
    the others. The answer counts what was skipped, with the reason. A task of another app counts as not
    found. Published tasks with `for_all_testers` are given to everyone who tests.

    Args:
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTasksPublishResult]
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
    body: BetaTasksPublishRequest
    | BetaTasksPublishRequest
    | BetaTasksPublishRequest
    | Unset = UNSET,
) -> BetaTasksPublishResult | None:
    """Publish several beta tasks

     Publish the listed tasks of one app, or all its drafts. A task that can't be published doesn't stop
    the others. The answer counts what was skipped, with the reason. A task of another app counts as not
    found. Published tasks with `for_all_testers` are given to everyone who tests.

    Args:
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTasksPublishResult
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTasksPublishRequest
    | BetaTasksPublishRequest
    | BetaTasksPublishRequest
    | Unset = UNSET,
) -> Response[BetaTasksPublishResult]:
    """Publish several beta tasks

     Publish the listed tasks of one app, or all its drafts. A task that can't be published doesn't stop
    the others. The answer counts what was skipped, with the reason. A task of another app counts as not
    found. Published tasks with `for_all_testers` are given to everyone who tests.

    Args:
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTasksPublishResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTasksPublishRequest
    | BetaTasksPublishRequest
    | BetaTasksPublishRequest
    | Unset = UNSET,
) -> BetaTasksPublishResult | None:
    """Publish several beta tasks

     Publish the listed tasks of one app, or all its drafts. A task that can't be published doesn't stop
    the others. The answer counts what was skipped, with the reason. A task of another app counts as not
    found. Published tasks with `for_all_testers` are given to everyone who tests.

    Args:
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.
        body (BetaTasksPublishRequest): Either a list or everything, never both and never neither.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTasksPublishResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
