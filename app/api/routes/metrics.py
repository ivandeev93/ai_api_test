from fastapi import APIRouter

from app.services.metrics_service import metrics_service

router = APIRouter(
    prefix="/api/metrics",
    tags=["Metrics"],
)


@router.get("")
async def metrics():
    return metrics_service.get_metrics()