from fastapi import APIRouter, Request, status

from app.core.config import settings
from app.schemas.contact import ContactRequest, ContactResponse
from app.services.contact_service import contact_service
from app.services.rate_limit_service import rate_limit_service


router = APIRouter(
    prefix="/api/contact",
    tags=["Contact"],
)


@router.post(
    "",
    response_model=ContactResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new contact request",
)
async def send_contact(
    request: Request,
    body: ContactRequest,
):

    client_ip = (
        request.headers.get("X-Forwarded-For")
        or request.client.host
    )

    rate_limit_service.check(
        ip=client_ip,
        limit=settings.RATE_LIMIT_REQUESTS,
        window=settings.RATE_LIMIT_WINDOW,
    )

    return await contact_service.process_contact(body)