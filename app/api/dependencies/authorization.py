from collections.abc import Callable
from typing import Annotated

from fastapi import Depends

from app.api.dependencies.authentication import TokenClaimsDependency
from app.core.exceptions import AuthorizationError
from app.core.security import TokenClaims
from app.domain.models.role import Permission, ROLE_PERMISSIONS


def require_permission(permission: Permission) -> Callable:
    async def dependency(claims: TokenClaimsDependency) -> TokenClaims:
        granted: set[Permission] = set()
        for role in claims.roles:
            granted.update(ROLE_PERMISSIONS.get(role, frozenset()))
        if permission not in granted:
            raise AuthorizationError()
        return claims

    return dependency
