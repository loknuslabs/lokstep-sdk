from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.beta_tasks_assign_request import BetaTasksAssignRequest
from ...models.beta_tasks_assign_result import BetaTasksAssignResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BetaTasksAssignRequest | BetaTasksAssignRequest | BetaTasksAssignRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/beta-tasks/assign/",
    }

    if isinstance(body, BetaTasksAssignRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BetaTasksAssignResult | None:
    if response.status_code == 200:
        response_200 = BetaTasksAssignResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BetaTasksAssignResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTasksAssignRequest | BetaTasksAssignRequest | BetaTasksAssignRequest | Unset = UNSET,
) -> Response[BetaTasksAssignResult]:
    """Assign several beta tasks to several testers

     Give the listed published tasks of one app, or all of them, to the listed testers, or to all.
    Someone who has a task keeps it as it is. What can't be assigned doesn't stop the rest: the answer
    counts it, with the reason. A task or tester of another app counts as not found. Each tester gets
    one email.

    `all_testers` also turns on `for_all_testers` for these tasks, so people who join later get them
    too.

    Args:
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTasksAssignResult]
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
    body: BetaTasksAssignRequest | BetaTasksAssignRequest | BetaTasksAssignRequest | Unset = UNSET,
) -> BetaTasksAssignResult | None:
    """Assign several beta tasks to several testers

     Give the listed published tasks of one app, or all of them, to the listed testers, or to all.
    Someone who has a task keeps it as it is. What can't be assigned doesn't stop the rest: the answer
    counts it, with the reason. A task or tester of another app counts as not found. Each tester gets
    one email.

    `all_testers` also turns on `for_all_testers` for these tasks, so people who join later get them
    too.

    Args:
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTasksAssignResult
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTasksAssignRequest | BetaTasksAssignRequest | BetaTasksAssignRequest | Unset = UNSET,
) -> Response[BetaTasksAssignResult]:
    """Assign several beta tasks to several testers

     Give the listed published tasks of one app, or all of them, to the listed testers, or to all.
    Someone who has a task keeps it as it is. What can't be assigned doesn't stop the rest: the answer
    counts it, with the reason. A task or tester of another app counts as not found. Each tester gets
    one email.

    `all_testers` also turns on `for_all_testers` for these tasks, so people who join later get them
    too.

    Args:
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTasksAssignResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTasksAssignRequest | BetaTasksAssignRequest | BetaTasksAssignRequest | Unset = UNSET,
) -> BetaTasksAssignResult | None:
    """Assign several beta tasks to several testers

     Give the listed published tasks of one app, or all of them, to the listed testers, or to all.
    Someone who has a task keeps it as it is. What can't be assigned doesn't stop the rest: the answer
    counts it, with the reason. A task or tester of another app counts as not found. Each tester gets
    one email.

    `all_testers` also turns on `for_all_testers` for these tasks, so people who join later get them
    too.

    Args:
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.
        body (BetaTasksAssignRequest): Either a list or everything, never both and never neither.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTasksAssignResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
