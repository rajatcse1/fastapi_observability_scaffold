from uuid import UUID, uuid4

from app.core.security import PasswordService
from app.domain.models.role import Role
from app.domain.models.user import User
from app.domain.repositories.user_repository import UserRepository


class InMemoryUserRepository(UserRepository):
    def __init__(self) -> None:
        users = [
            User(
                id=uuid4(),
                username="admin",
                email="admin@example.com",
                hashed_password=PasswordService.hash("AdminPass123!"),
                roles=frozenset({Role.ADMIN}),
            ),
            User(
                id=uuid4(),
                username="auditor",
                email="auditor@example.com",
                hashed_password=PasswordService.hash("AuditorPass123!"),
                roles=frozenset({Role.AUDITOR}),
            ),
            User(
                id=uuid4(),
                username="user",
                email="user@example.com",
                hashed_password=PasswordService.hash("UserPass123!"),
                roles=frozenset({Role.USER}),
            ),
        ]
        self.by_id = {user.id: user for user in users}
        self.by_username = {user.username: user for user in users}

    async def get_by_username(self, username: str) -> User | None:
        return self.by_username.get(username)

    async def get_by_id(self, user_id: UUID) -> User | None:
        return self.by_id.get(user_id)

    async def healthcheck(self) -> bool:
        return True
