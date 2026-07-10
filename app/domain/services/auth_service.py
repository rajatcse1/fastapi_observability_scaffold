from app.core.exceptions import AuthenticationError, InvalidCredentialsError
from app.core.security import JwtService, PasswordService
from app.domain.repositories.user_repository import UserRepository


class AuthService:
    def __init__(self, users: UserRepository, jwt_service: JwtService) -> None:
        self.users = users
        self.jwt_service = jwt_service

    async def authenticate(self, username: str, password: str) -> tuple[str, int]:
        user = await self.users.get_by_username(username)
        if user is None or not PasswordService.verify(password, user.hashed_password):
            raise InvalidCredentialsError()
        if not user.is_active:
            raise AuthenticationError("The user account is disabled")
        token = self.jwt_service.create_access_token(user.id, user.username, user.roles)
        return token, self.jwt_service.access_token_minutes * 60
