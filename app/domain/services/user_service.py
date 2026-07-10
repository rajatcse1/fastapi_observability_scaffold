from uuid import UUID

from app.core.exceptions import ResourceNotFoundError
from app.domain.models.user import User
from app.domain.repositories.user_repository import UserRepository


class UserService:
    def __init__(self, users: UserRepository) -> None:
        self.users = users

    async def get_current_user(self, user_id: UUID) -> User:
        user = await self.users.get_by_id(user_id)
        if user is None or not user.is_active:
            raise ResourceNotFoundError("The authenticated user no longer exists")
        return user
