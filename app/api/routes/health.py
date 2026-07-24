from fastapi import APIRouter

from app.core.config import settings


router = APIRouter(
    prefix="/api/health",
    tags=["Health"],
)


@router.get("")
async def health():

    return {
        "status": "ok",
        "version": settings.APP_VERSION,
    }