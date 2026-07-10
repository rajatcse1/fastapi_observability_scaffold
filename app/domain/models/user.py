from dataclasses import dataclass
from uuid import UUID

from app.domain.models.role import Role


@dataclass(frozen=True, slots=True)
class User:
    id: UUID
    username: str
    email: str
    hashed_password: str
    roles: frozenset[Role]
    is_active: bool = True
