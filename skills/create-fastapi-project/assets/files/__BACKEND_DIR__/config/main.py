# [model-imports]

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.settings import settings
from core.api_error_handlers import register_exception_handlers
from core.api_examples import response_examples
# [imports]


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None]:
    # [lifespan]
    yield


tags_metadata = [
    # [tags]
    {"name": "System", "description": "Service status."},
]

app = FastAPI(
    title="__TITLE__ API",
    version="1.0.0",
    debug=settings.debug,
    openapi_tags=tags_metadata,
    swagger_ui_parameters={"persistAuthorization": True},
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

register_exception_handlers(app)
# [listeners]

# Every endpoint is served under /api.
api_router = APIRouter(prefix="/api")
# [routers]


@api_router.get(
    "/health",
    name="health",
    tags=["System"],
    responses=response_examples(200, {"ok": {"summary": "The service is up", "value": {"status": "ok"}}}),
)
async def health() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(api_router)
