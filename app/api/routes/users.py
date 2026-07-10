from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.dependencies.authentication import ContainerDependency
from app.api.dependencies.authorization import require_permission
from app.api.schemas import UserResponse
from app.core.security import TokenClaims
from app.domain.models.role import Permission
from app.domain.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    claims: Annotated[TokenClaims, Depends(require_permission(Permission.USER_READ_SELF))],
    container: ContainerDependency,
) -> UserResponse:
    user = await UserService(container.users).get_current_user(claims.user_id)
    return UserResponse(
        id=user.id,
        username=user.username,
        email=user.email,
        roles=sorted(role.value for role in user.roles),
        is_active=user.is_active,
    )
