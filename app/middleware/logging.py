import time
import uuid

from fastapi import Request

from app.core.logger import logger
from app.core.request_context import request_id_context


async def logging_middleware(
    request: Request,
    call_next,
):

    request_id = str(uuid.uuid4())

    request.state.request_id = request_id

    request_id_context.set(request_id)

    start = time.perf_counter()

    client_ip = (
        request.headers.get("X-Forwarded-For")
        or request.client.host
        if request.client
        else "unknown"
    )

    logger.info(
        f"Started {request.method} "
        f"{request.url.path} "
        f"from {client_ip}"
    )

    try:

        response = await call_next(request)

        elapsed = round(
            (time.perf_counter() - start) * 1000,
            2,
        )

        response.headers["X-Request-ID"] = request_id

        logger.info(
            f"Completed "
            f"status={response.status_code} "
            f"time={elapsed} ms"
        )

        return response

    except Exception:

        elapsed = round(
            (time.perf_counter() - start) * 1000,
            2,
        )

        logger.exception(
            f"Request failed "
            f"after {elapsed} ms"
        )

        raise