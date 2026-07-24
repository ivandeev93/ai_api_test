from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.logger import logger


class AppException(Exception):
    def __init__(
        self,
        message: str,
        status_code: int = 400,
    ):
        self.message = message
        self.status_code = status_code

        super().__init__(message)


class RateLimitException(AppException):

    def __init__(
        self,
        message: str = "Too many requests.",
    ):
        super().__init__(
            message=message,
            status_code=429,
        )


class EmailServiceException(AppException):

    def __init__(
        self,
        message: str = "Email service unavailable.",
    ):
        super().__init__(
            message=message,
            status_code=503,
        )


async def app_exception_handler(
    request: Request,
    exc: AppException,
):

    logger.warning(
        f"{request.url.path} | {exc.message}"
    )

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.message
        },
    )


async def global_exception_handler(
    request: Request,
    exc: Exception,
):

    logger.exception(exc)

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error"
        },
    )