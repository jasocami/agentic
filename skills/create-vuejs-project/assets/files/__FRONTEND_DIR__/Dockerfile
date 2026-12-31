ARG NODE_VERSION=__NODE_MAJOR__-bookworm-slim
FROM node:${NODE_VERSION}

# Node 25 and later no longer ship corepack. pnpm switches itself to the version pinned in package.json.
RUN npm install -g pnpm@__PNPM_VERSION__

WORKDIR /app
RUN chown node:node /app
USER node

# Dependencies first, so code edits do not trigger a reinstall. The files are owned by the node user (uid 1000),
# and a new node_modules volume inherits that ownership when Docker first fills it from the image.
COPY --chown=node:node package.json pnpm-lock.yaml pnpm-workspace.yaml ./
RUN --mount=type=cache,target=/home/node/.local/share/pnpm,uid=1000,gid=1000 \
    pnpm install --frozen-lockfile

COPY --chown=node:node . .

EXPOSE 8080
ENTRYPOINT ["pnpm"]
CMD ["dev", "--host", "0.0.0.0"]
