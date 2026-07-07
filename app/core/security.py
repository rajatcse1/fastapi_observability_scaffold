from dataclasses import dataclass
from fastapi import Header, HTTPException, status
from app.core.exceptions import PermissionDenied


@dataclass(frozen=True)
class CurrentUser:
    """Authenticated user context propagated by Tyk."""

    user_id: str
    email: str
    tenant_id: str
    roles: tuple[str, ...]


ROLE_PERMISSIONS: dict[str, set[str]] = {
    "admin": {"logs:read", "metrics:read", "traces:read", "agents:read", "cost:read", "authz:admin"},
    "viewer": {"logs:read", "metrics:read", "traces:read", "agents:read"},
    "finops": {"cost:read", "metrics:read"},
}


async def get_current_user(
    x_tyk_user_id: str | None = Header(default=None),
    x_tyk_email: str | None = Header(default=None),
    x_tyk_tenant_id: str | None = Header(default=None),
    x_tyk_roles: str | None = Header(default="viewer"),
) -> CurrentUser:
    """Build current user context from trusted Tyk headers.

    In production, only accept these headers from Tyk/private network. Do not
    expose FastAPI directly to the browser without gateway-level protection.
    """
    if not x_tyk_user_id or not x_tyk_email or not x_tyk_tenant_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing Tyk identity")
    roles = tuple(role.strip() for role in (x_tyk_roles or "viewer").split(",") if role.strip())
    return CurrentUser(user_id=x_tyk_user_id, email=x_tyk_email, tenant_id=x_tyk_tenant_id, roles=roles)


def require_permission(user: CurrentUser, permission: str) -> None:
    """Raise if user does not have the required permission."""
    permissions = set().union(*(ROLE_PERMISSIONS.get(role, set()) for role in user.roles))
    if permission not in permissions:
        raise PermissionDenied(permission)
