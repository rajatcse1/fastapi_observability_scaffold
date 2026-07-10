from typing import Annotated

from fastapi import Depends, Request
from fastapi.security import OAuth2PasswordBearer

from app.core.security import TokenClaims
from app.infrastructure.container import Container

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/token")


def get_container(request: Request) -> Container:
    return request.app.state.container


ContainerDependency = Annotated[Container, Depends(get_container)]


async def get_token_claims(
    token: Annotated[str, Depends(oauth2_scheme)],
    container: ContainerDependency,
) -> TokenClaims:
    return container.jwt.decode_access_token(token)


TokenClaimsDependency = Annotated[TokenClaims, Depends(get_token_claims)]
