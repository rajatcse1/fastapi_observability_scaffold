from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from uuid import UUID

import jwt
from jwt import InvalidTokenError
from pwdlib import PasswordHash

from app.core.exceptions import InvalidAccessTokenError
from app.domain.models.role import Role

_password_hash = PasswordHash.recommended()


@dataclass(frozen=True, slots=True)
class TokenClaims:
    user_id: UUID
    username: str
    roles: frozenset[Role]


class PasswordService:
    @staticmethod
    def hash(password: str) -> str:
        return _password_hash.hash(password)

    @staticmethod
    def verify(password: str, hashed_password: str) -> bool:
        return _password_hash.verify(password, hashed_password)


class JwtService:
    def __init__(
        self,
        *,
        secret: str,
        algorithm: str,
        issuer: str,
        audience: str,
        access_token_minutes: int,
    ) -> None:
        self.secret = secret
        self.algorithm = algorithm
        self.issuer = issuer
        self.audience = audience
        self.access_token_minutes = access_token_minutes

    def create_access_token(self, user_id: UUID, username: str, roles: frozenset[Role]) -> str:
        now = datetime.now(UTC)
        return jwt.encode(
            {
                "sub": str(user_id),
                "username": username,
                "roles": [role.value for role in roles],
                "iat": now,
                "nbf": now,
                "exp": now + timedelta(minutes=self.access_token_minutes),
                "iss": self.issuer,
                "aud": self.audience,
                "type": "access",
            },
            self.secret,
            algorithm=self.algorithm,
        )

    def decode_access_token(self, token: str) -> TokenClaims:
        try:
            payload = jwt.decode(
                token,
                self.secret,
                algorithms=[self.algorithm],
                issuer=self.issuer,
                audience=self.audience,
                options={"require": ["sub", "exp", "iat", "iss", "aud"]},
            )
            if payload.get("type") != "access":
                raise InvalidAccessTokenError()
            return TokenClaims(
                user_id=UUID(payload["sub"]),
                username=str(payload["username"]),
                roles=frozenset(Role(role) for role in payload.get("roles", [])),
            )
        except (InvalidTokenError, KeyError, ValueError) as exc:
            raise InvalidAccessTokenError() from exc
