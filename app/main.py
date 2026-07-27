from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.contact import router as contact_router
from app.api.routes.health import router as health_router
from app.api.routes.metrics import router as metrics_router

from app.core.config import settings
from app.core.exceptions import (
    AppException,
    app_exception_handler,
    global_exception_handler,
)

from app.middleware.logging import logging_middleware


app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)


# Middleware для логирования запросов
app.middleware("http")(logging_middleware)


# Обработка ошибок приложения
app.add_exception_handler(AppException, app_exception_handler)

# Обработка неожиданных ошибок
app.add_exception_handler(Exception, global_exception_handler)


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=[
        "GET",
        "POST",
        "OPTIONS",
    ],
    allow_headers=[
        "Content-Type",
        "Authorization",
    ],
)


# API routes
app.include_router(contact_router)
app.include_router(health_router)
app.include_router(metrics_router)


@app.get("/")
async def root():

    return {
        "message": "Backend Test API is running.",
        "version": settings.APP_VERSION,
    }