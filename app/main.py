import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import FRONTEND_URL
from app.database.database import Base, engine
from app.middleware.request_middleware import RequestMiddleware
from app.routers import (
    admin_router,
    auth_router,
    resource_router,
    user_router,
)

logging.basicConfig(level=logging.INFO)

# Import models before create_all so SQLAlchemy knows the tables.
from app.models.models import LearningResource, User  # noqa: F401,E402

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Secure Learning Portal",
    version="1.0.0",
    description="Secure Learning Portal - FastAPI + JWT + MySQL",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=[
        "GET",
        "POST",
        "PUT",
        "PATCH",
        "DELETE",
        "OPTIONS",
    ],
    allow_headers=["Authorization", "Content-Type"],
)

app.add_middleware(RequestMiddleware)

app.include_router(auth_router.router)
app.include_router(user_router.router)
app.include_router(resource_router.router)
app.include_router(admin_router.router)


@app.get("/health", tags=["System"])
def health_check():
    return {
        "status": "ok",
        "service": "Secure Learning Portal",
    }
