from typing import Annotated
from uuid import UUID

from fastapi import Depends, Request

from app.core.config import get_settings
from app.core.exceptions import AuthenticationError
from app.core.security import TokenClaims
from app.domain.models.role import Role
from app.infrastructure.container import Container


def get_container(request: Request) -> Container:
    return request.app.state.container


ContainerDependency = Annotated[Container, Depends(get_container)]


def _parse_roles(raw_roles: str) -> frozenset[Role]:
    try:
        return frozenset(Role(role.strip()) for role in raw_roles.split(",") if role.strip())
    except ValueError as exc:
        raise AuthenticationError("Gateway supplied an invalid user role") from exc


async def get_gateway_claims(
    request: Request,
    container: ContainerDependency,
) -> TokenClaims:
    settings = get_settings()
    username = request.headers.get(settings.gateway_user_header)
    if not username:
        raise AuthenticationError("Missing authenticated user header")

    user = await container.users.get_by_username(username)
    if user is None:
        raise AuthenticationError("Authenticated user is not registered")
    if not user.is_active:
        raise AuthenticationError("The user account is disabled")

    raw_user_id = request.headers.get(settings.gateway_user_id_header)
    if raw_user_id is None:
        user_id = user.id
    else:
        try:
            user_id = UUID(raw_user_id)
        except ValueError as exc:
            raise AuthenticationError("Gateway supplied an invalid user id") from exc
        if user_id != user.id:
            raise AuthenticationError("Authenticated user header does not match registered user")

    raw_roles = request.headers.get(settings.gateway_user_roles_header)
    roles = user.roles if raw_roles is None else _parse_roles(raw_roles)

    return TokenClaims(user_id=user_id, username=username, roles=roles)


TokenClaimsDependency = Annotated[TokenClaims, Depends(get_gateway_claims)]
