FROM python:__PYTHON_VERSION__-slim AS base

COPY --from=ghcr.io/astral-sh/uv:__UV_VERSION__ /uv /uvx /bin/

WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PROJECT_ENVIRONMENT=/usr/local UV_PYTHON_DOWNLOADS=never

# Development: with the test and lint tools. Compose builds this stage and mounts the source over /app.
FROM base AS dev
# Keeps __pycache__ folders out of the mounted source.
ENV PYTHONDONTWRITEBYTECODE=1
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-install-project
COPY . .
EXPOSE 8000
ENTRYPOINT ["./entrypoint.sh"]
CMD ["dev"]

# Production: the default stage of "docker build", without the development tools.
FROM base AS production
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev --no-install-project
COPY . .
EXPOSE 8000
ENTRYPOINT ["./entrypoint.sh"]
