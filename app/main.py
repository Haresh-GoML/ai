from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.tickets import router as ticket_router
from app.core.config import settings
from app.middleware.response_time import (
    response_time_middleware,
)

from app.api.ai import router
from app.api.health import router as health_router
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.API_VERSION,
)
app.include_router(health_router)
app.middleware("http")(response_time_middleware)
app.include_router(ticket_router)
app.include_router(router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def home():
    return {
        "message": "Welcome to AI Service Desk"
    }