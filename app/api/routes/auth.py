from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.api.dependencies.authentication import ContainerDependency
from app.api.schemas import TokenResponse
from app.domain.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/token", response_model=TokenResponse)
async def issue_token(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    container: ContainerDependency,
) -> TokenResponse:
    token, expires_in = await AuthService(container.users, container.jwt).authenticate(
        form.username,
        form.password,
    )
    return TokenResponse(access_token=token, expires_in=expires_in)
