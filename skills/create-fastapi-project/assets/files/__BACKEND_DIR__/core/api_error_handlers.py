from typing import Any

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from starlette.exceptions import HTTPException as StarletteHTTPException

from core.api_exceptions import AppError


class ErrorResponse(BaseModel):
    code: str
    message: str


def error_responses(*errors: type[AppError]) -> dict[int | str, dict[str, Any]]:
    grouped: dict[int, list[type[AppError]]] = {}
    for err in errors:
        grouped.setdefault(err.status_code, []).append(err)

    result: dict[int | str, dict[str, Any]] = {}
    for code, errs in grouped.items():
        examples = {
            e.error_code: {"summary": e.error_code, "value": {"code": e.error_code, "message": e.message}} for e in errs
        }
        result[code] = {
            "model": ErrorResponse,
            "description": " / ".join(e.message for e in errs),
            "content": {"application/json": {"examples": examples}},
        }
    return result


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def app_error_handler(_request: Request, exc: Exception) -> JSONResponse:
        assert isinstance(exc, AppError)
        content = ErrorResponse(code=exc.error_code, message=exc.message).model_dump()
        return JSONResponse(status_code=exc.status_code, content=content, headers=exc.headers)

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(_request: Request, exc: Exception) -> JSONResponse:
        assert isinstance(exc, StarletteHTTPException)
        code = f"http_{exc.status_code}"
        message = exc.detail if isinstance(exc.detail, str) else "HTTP exception occurred."
        content = ErrorResponse(code=code, message=message).model_dump()
        return JSONResponse(status_code=exc.status_code, content=content, headers=exc.headers)

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(_request: Request, exc: Exception) -> JSONResponse:
        assert isinstance(exc, RequestValidationError)
        first_error = exc.errors()[0] if exc.errors() else {}
        msg = first_error.get("msg", "Validation error occurred.").removeprefix("Value error, ")
        field = ".".join(str(loc) for loc in first_error.get("loc", ()) if loc != "body")
        if field:
            msg = f"{field}: {msg}"
        content = ErrorResponse(code="validation_error", message=msg).model_dump()
        return JSONResponse(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, content=content)
