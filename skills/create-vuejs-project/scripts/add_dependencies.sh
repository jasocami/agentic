#!/bin/sh
# Resolves the newest releases and writes package.json and pnpm-lock.yaml, inside a Node container.
#   add_dependencies.sh FRONTEND_DIR NODE_MAJOR PNPM_VERSION
set -e

dir=$(cd "$1" && pwd)
node_major=$2
# The store stays inside the container, not in the project.
pnpm="npx -y pnpm@$3 --store-dir /tmp/pnpm-store"

# Version limits. Everything else takes the newest release. Remove a limit once its reason is gone.
#   typescript ~6.0: typescript-eslint does not support TypeScript 7, so ESLint fails to start.
#   sass-embedded ^1: Vite's peer range is ^1.70, so 2.x is unsupported.
limits="typescript@~6.0.0 sass-embedded@^1"

docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$dir":/app -w /app "node:$node_major-bookworm-slim" sh -ec "
  $pnpm add --lockfile-only vue vue-router pinia vuetify @mdi/font @fontsource/roboto
  $pnpm add --lockfile-only -D @tsconfig/node$node_major @types/jsdom @types/node@^$node_major @vitejs/plugin-vue \
    @vitest/eslint-plugin @vue/eslint-config-typescript @vue/test-utils @vue/tsconfig eslint eslint-config-prettier \
    eslint-plugin-oxlint eslint-plugin-vue jiti jsdom npm-run-all2 oxlint prettier $limits vite \
    vite-plugin-vue-devtools vite-plugin-vuetify vitest vue-eslint-parser vue-tsc
"
