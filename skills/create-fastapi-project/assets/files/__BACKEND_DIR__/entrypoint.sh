#!/bin/sh
set -e

alembic upgrade head

# "dev" reloads on every change. Without an argument, the server runs for production.
exec fastapi "${1:-run}" config/main.py --host 0.0.0.0 --port 8000
