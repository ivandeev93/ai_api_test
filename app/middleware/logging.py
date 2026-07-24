import time

from fastapi import Request

from app.core.logger import logger


async def logging_middleware(
    request: Request,
    call_next,
):
    start_time = time.time()

    client_ip = request.client.host if request.client else "unknown"

    try:
        response = await call_next(request)

        process_time = round(
            (time.time() - start_time) * 1000,
            2,
        )

        logger.info(
            "Request | "
            f"IP: {client_ip} | "
            f"{request.method} {request.url.path} | "
            f"Status: {response.status_code} | "
            f"Time: {process_time} ms"
        )

        return response

    except Exception:
        process_time = round(
            (time.time() - start_time) * 1000,
            2,
        )

        logger.exception(
            "Request failed | "
            f"IP: {client_ip} | "
            f"{request.method} {request.url.path} | "
            f"Time: {process_time} ms"
        )

        raise