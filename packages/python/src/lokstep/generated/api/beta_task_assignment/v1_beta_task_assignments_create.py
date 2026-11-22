from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.beta_task_assignment import BetaTaskAssignment
from ...models.beta_task_assignment_request import BetaTaskAssignmentRequest
from ...models.paginated_beta_task_assignment_list import PaginatedBetaTaskAssignmentList
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: BetaTaskAssignmentRequest
    | BetaTaskAssignmentRequest
    | BetaTaskAssignmentRequest
    | Unset = UNSET,
    beta_program: str | Unset = UNSET,
    page: int | Unset = UNSET,
    task: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["beta_program"] = beta_program

    params["page"] = page

    params["task"] = task

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/beta-task-assignments/",
        "params": params,
    }

    if isinstance(body, BetaTaskAssignmentRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, BetaTaskAssignmentRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, BetaTaskAssignmentRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BetaTaskAssignment | PaginatedBetaTaskAssignmentList | None:
    if response.status_code == 200:
        response_200 = PaginatedBetaTaskAssignmentList.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = BetaTaskAssignment.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BetaTaskAssignment | PaginatedBetaTaskAssignmentList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTaskAssignmentRequest
    | BetaTaskAssignmentRequest
    | BetaTaskAssignmentRequest
    | Unset = UNSET,
    beta_program: str | Unset = UNSET,
    page: int | Unset = UNSET,
    task: str | Unset = UNSET,
) -> Response[BetaTaskAssignment | PaginatedBetaTaskAssignmentList]:
    """List or create beta task assignments (organization)

    Args:
        beta_program (str | Unset):
        page (int | Unset):
        task (str | Unset):
        body (BetaTaskAssignmentRequest):
        body (BetaTaskAssignmentRequest):
        body (BetaTaskAssignmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTaskAssignment | PaginatedBetaTaskAssignmentList]
    """

    kwargs = _get_kwargs(
        body=body,
        beta_program=beta_program,
        page=page,
        task=task,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTaskAssignmentRequest
    | BetaTaskAssignmentRequest
    | BetaTaskAssignmentRequest
    | Unset = UNSET,
    beta_program: str | Unset = UNSET,
    page: int | Unset = UNSET,
    task: str | Unset = UNSET,
) -> BetaTaskAssignment | PaginatedBetaTaskAssignmentList | None:
    """List or create beta task assignments (organization)

    Args:
        beta_program (str | Unset):
        page (int | Unset):
        task (str | Unset):
        body (BetaTaskAssignmentRequest):
        body (BetaTaskAssignmentRequest):
        body (BetaTaskAssignmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTaskAssignment | PaginatedBetaTaskAssignmentList
    """

    return sync_detailed(
        client=client,
        body=body,
        beta_program=beta_program,
        page=page,
        task=task,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTaskAssignmentRequest
    | BetaTaskAssignmentRequest
    | BetaTaskAssignmentRequest
    | Unset = UNSET,
    beta_program: str | Unset = UNSET,
    page: int | Unset = UNSET,
    task: str | Unset = UNSET,
) -> Response[BetaTaskAssignment | PaginatedBetaTaskAssignmentList]:
    """List or create beta task assignments (organization)

    Args:
        beta_program (str | Unset):
        page (int | Unset):
        task (str | Unset):
        body (BetaTaskAssignmentRequest):
        body (BetaTaskAssignmentRequest):
        body (BetaTaskAssignmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BetaTaskAssignment | PaginatedBetaTaskAssignmentList]
    """

    kwargs = _get_kwargs(
        body=body,
        beta_program=beta_program,
        page=page,
        task=task,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BetaTaskAssignmentRequest
    | BetaTaskAssignmentRequest
    | BetaTaskAssignmentRequest
    | Unset = UNSET,
    beta_program: str | Unset = UNSET,
    page: int | Unset = UNSET,
    task: str | Unset = UNSET,
) -> BetaTaskAssignment | PaginatedBetaTaskAssignmentList | None:
    """List or create beta task assignments (organization)

    Args:
        beta_program (str | Unset):
        page (int | Unset):
        task (str | Unset):
        body (BetaTaskAssignmentRequest):
        body (BetaTaskAssignmentRequest):
        body (BetaTaskAssignmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BetaTaskAssignment | PaginatedBetaTaskAssignmentList
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            beta_program=beta_program,
            page=page,
            task=task,
        )
    ).parsed
