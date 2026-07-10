import structlog
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.api.error_responses import error_response
from app.core.error_codes import ErrorCode
from app.core.exceptions import ApplicationError

logger = structlog.get_logger()


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(ApplicationError)
    async def handle_application_error(request: Request, exc: ApplicationError):
        logger.warning(
            "application_error",
            error_code=exc.code.value,
            status_code=exc.status_code,
            retryable=exc.retryable,
        )
        headers = {"WWW-Authenticate": "Bearer"} if exc.status_code == 401 else None
        return error_response(
            request,
            status_code=exc.status_code,
            code=exc.code.value,
            message=exc.message,
            details=exc.details,
            retryable=exc.retryable,
            headers=headers,
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(request: Request, exc: RequestValidationError):
        details = [
            {
                "field": ".".join(str(v) for v in item["loc"] if v not in {"body", "query"}),
                "message": item["msg"],
                "type": item["type"],
            }
            for item in exc.errors()
        ]
        return error_response(
            request,
            status_code=422,
            code=ErrorCode.VALIDATION_ERROR.value,
            message="The request contains invalid data",
            details=details,
        )

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_error(request: Request, exc: StarletteHTTPException):
        return error_response(
            request,
            status_code=exc.status_code,
            code=f"HTTP_{exc.status_code}",
            message=str(exc.detail),
        )

    @app.exception_handler(Exception)
    async def handle_unexpected_error(request: Request, exc: Exception):
        span = trace.get_current_span()
        span.record_exception(exc)
        span.set_status(Status(StatusCode.ERROR, ErrorCode.INTERNAL_SERVER_ERROR.value))
        logger.exception(
            "unhandled_exception",
            error_code=ErrorCode.INTERNAL_SERVER_ERROR.value,
            exception_type=type(exc).__name__,
        )
        return error_response(
            request,
            status_code=500,
            code=ErrorCode.INTERNAL_SERVER_ERROR.value,
            message="An unexpected error occurred",
        )
