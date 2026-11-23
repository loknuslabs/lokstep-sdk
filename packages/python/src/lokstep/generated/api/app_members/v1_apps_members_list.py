from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_app_member_accepted_list import PaginatedAppMemberAcceptedList
from ...models.paginated_app_member_list import PaginatedAppMemberList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: UUID,
    *,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/apps/{app_id}/members/".format(
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PaginatedAppMemberAcceptedList | PaginatedAppMemberList | None:
    if response.status_code == 200:
        response_200 = PaginatedAppMemberList.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = PaginatedAppMemberAcceptedList.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PaginatedAppMemberAcceptedList | PaginatedAppMemberList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> Response[PaginatedAppMemberAcceptedList | PaginatedAppMemberList]:
    """List or add application members

     List the members of an application, or grant a role by exact email. Adding never reveals whether the
    email has an account: an address with a verified account is granted the role, any other address
    receives a pending invitation that is claimed once the address is verified. Allowed for app admins,
    organization owners and admins, and staff. App admins cannot grant `admin`.

    Args:
        app_id (UUID):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedAppMemberAcceptedList | PaginatedAppMemberList]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> PaginatedAppMemberAcceptedList | PaginatedAppMemberList | None:
    """List or add application members

     List the members of an application, or grant a role by exact email. Adding never reveals whether the
    email has an account: an address with a verified account is granted the role, any other address
    receives a pending invitation that is claimed once the address is verified. Allowed for app admins,
    organization owners and admins, and staff. App admins cannot grant `admin`.

    Args:
        app_id (UUID):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedAppMemberAcceptedList | PaginatedAppMemberList
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
        page=page,
    ).parsed


async def asyncio_detailed(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> Response[PaginatedAppMemberAcceptedList | PaginatedAppMemberList]:
    """List or add application members

     List the members of an application, or grant a role by exact email. Adding never reveals whether the
    email has an account: an address with a verified account is granted the role, any other address
    receives a pending invitation that is claimed once the address is verified. Allowed for app admins,
    organization owners and admins, and staff. App admins cannot grant `admin`.

    Args:
        app_id (UUID):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedAppMemberAcceptedList | PaginatedAppMemberList]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
) -> PaginatedAppMemberAcceptedList | PaginatedAppMemberList | None:
    """List or add application members

     List the members of an application, or grant a role by exact email. Adding never reveals whether the
    email has an account: an address with a verified account is granted the role, any other address
    receives a pending invitation that is claimed once the address is verified. Allowed for app admins,
    organization owners and admins, and staff. App admins cannot grant `admin`.

    Args:
        app_id (UUID):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedAppMemberAcceptedList | PaginatedAppMemberList
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            page=page,
        )
    ).parsed
