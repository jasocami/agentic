#!/bin/sh
set -e

name=$1
if [ -z "$name" ]; then
  echo "usage: startapp.sh <name>   (lowercase, underscores, no hyphens)"
  exit 1
fi

dir="apps/$name"
if [ -e "$dir" ]; then
  echo "$dir already exists"
  exit 1
fi

# Empty files on purpose: a route without a response model and examples would fail the API example tests.
mkdir -p "$dir"
touch "$dir/__init__.py" "$dir/models.py" "$dir/schemas.py" "$dir/services.py" "$dir/router.py" "$dir/examples.py"

echo "Created $dir. Fill it in, then register it: router and tags in config/main.py, models in alembic/env.py."
