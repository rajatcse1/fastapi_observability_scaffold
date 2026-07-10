from pydantic import BaseModel


class CurrentUserResponse(BaseModel):
    """Authenticated user identity for UI display."""

    user_id: str
    email: str
    tenant_id: str
    roles: tuple[str, ...]
