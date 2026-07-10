from fastapi import APIRouter, Depends

from app.core.security import CurrentUser, get_current_user
from app.schemas.users import CurrentUserResponse

router = APIRouter()


@router.get("/me", response_model=CurrentUserResponse, summary="Get current user")
async def get_me(user: CurrentUser = Depends(get_current_user)) -> CurrentUserResponse:
    """Return the authenticated user context propagated by Tyk."""
    return CurrentUserResponse(
        user_id=user.user_id,
        email=user.email,
        tenant_id=user.tenant_id,
        roles=user.roles,
    )
