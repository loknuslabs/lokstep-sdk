from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.git_hub_app_installation_request_request import GitHubAppInstallationRequestRequest
from ...models.git_hub_app_installation_response import GitHubAppInstallationResponse
from typing import cast


def _get_kwargs(
    *,
    body: GitHubAppInstallationRequestRequest
    | GitHubAppInstallationRequestRequest
    | GitHubAppInstallationRequestRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/integrations/github/app/installations/",
    }

    if isinstance(body, GitHubAppInstallationRequestRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, GitHubAppInstallationRequestRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, GitHubAppInstallationRequestRequest):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GitHubAppInstallationResponse | None:
    if response.status_code == 200:
        response_200 = GitHubAppInstallationResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GitHubAppInstallationResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GitHubAppInstallationRequestRequest
    | GitHubAppInstallationRequestRequest
    | GitHubAppInstallationRequestRequest
    | Unset = UNSET,
) -> Response[GitHubAppInstallationResponse]:
    """Connect a GitHub App installation

     Called after GitHub redirects back from the installation. The signed `state` must have been issued
    to this user, and the GitHub authorization `code` proves the user can access the installation.
    Returns the connection id and the repositories it can see; link one with the repositories endpoint.

    Args:
        body (GitHubAppInstallationRequestRequest):
        body (GitHubAppInstallationRequestRequest):
        body (GitHubAppInstallationRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GitHubAppInstallationResponse]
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
    body: GitHubAppInstallationRequestRequest
    | GitHubAppInstallationRequestRequest
    | GitHubAppInstallationRequestRequest
    | Unset = UNSET,
) -> GitHubAppInstallationResponse | None:
    """Connect a GitHub App installation

     Called after GitHub redirects back from the installation. The signed `state` must have been issued
    to this user, and the GitHub authorization `code` proves the user can access the installation.
    Returns the connection id and the repositories it can see; link one with the repositories endpoint.

    Args:
        body (GitHubAppInstallationRequestRequest):
        body (GitHubAppInstallationRequestRequest):
        body (GitHubAppInstallationRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GitHubAppInstallationResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GitHubAppInstallationRequestRequest
    | GitHubAppInstallationRequestRequest
    | GitHubAppInstallationRequestRequest
    | Unset = UNSET,
) -> Response[GitHubAppInstallationResponse]:
    """Connect a GitHub App installation

     Called after GitHub redirects back from the installation. The signed `state` must have been issued
    to this user, and the GitHub authorization `code` proves the user can access the installation.
    Returns the connection id and the repositories it can see; link one with the repositories endpoint.

    Args:
        body (GitHubAppInstallationRequestRequest):
        body (GitHubAppInstallationRequestRequest):
        body (GitHubAppInstallationRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GitHubAppInstallationResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: GitHubAppInstallationRequestRequest
    | GitHubAppInstallationRequestRequest
    | GitHubAppInstallationRequestRequest
    | Unset = UNSET,
) -> GitHubAppInstallationResponse | None:
    """Connect a GitHub App installation

     Called after GitHub redirects back from the installation. The signed `state` must have been issued
    to this user, and the GitHub authorization `code` proves the user can access the installation.
    Returns the connection id and the repositories it can see; link one with the repositories endpoint.

    Args:
        body (GitHubAppInstallationRequestRequest):
        body (GitHubAppInstallationRequestRequest):
        body (GitHubAppInstallationRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GitHubAppInstallationResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
