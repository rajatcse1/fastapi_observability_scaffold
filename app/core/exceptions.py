from typing import Any

from app.core.error_codes import ErrorCode


class ApplicationError(Exception):
    def __init__(
        self,
        *,
        code: ErrorCode,
        message: str,
        status_code: int,
        details: list[dict[str, Any]] | None = None,
        retryable: bool = False,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.status_code = status_code
        self.details = details or []
        self.retryable = retryable


class AuthenticationError(ApplicationError):
    def __init__(self, message: str = "Valid authentication credentials are required") -> None:
        super().__init__(
            code=ErrorCode.AUTHENTICATION_REQUIRED,
            message=message,
            status_code=401,
        )


class InvalidCredentialsError(ApplicationError):
    def __init__(self) -> None:
        super().__init__(
            code=ErrorCode.INVALID_CREDENTIALS,
            message="Invalid username or password",
            status_code=401,
        )


class InvalidAccessTokenError(ApplicationError):
    def __init__(self) -> None:
        super().__init__(
            code=ErrorCode.INVALID_ACCESS_TOKEN,
            message="The access token is invalid or expired",
            status_code=401,
        )


class AuthorizationError(ApplicationError):
    def __init__(self) -> None:
        super().__init__(
            code=ErrorCode.PERMISSION_DENIED,
            message="You do not have permission to perform this operation",
            status_code=403,
        )


class ResourceNotFoundError(ApplicationError):
    def __init__(self, message: str = "The requested resource was not found") -> None:
        super().__init__(
            code=ErrorCode.RESOURCE_NOT_FOUND,
            message=message,
            status_code=404,
        )


class DependencyUnavailableError(ApplicationError):
    def __init__(self, message: str = "A required service is temporarily unavailable") -> None:
        super().__init__(
            code=ErrorCode.DEPENDENCY_UNAVAILABLE,
            message=message,
            status_code=503,
            retryable=True,
        )
