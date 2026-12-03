# syntax=docker/dockerfile:1

FROM oven/bun:1.3.11-alpine AS build

ARG UPSTREAM_REF=main

RUN apk add --no-cache git

WORKDIR /src

RUN git init -q \
    && git remote add origin https://github.com/lbr77/SideImpactor.git \
    && git fetch --depth 1 origin "${UPSTREAM_REF}" \
    && git checkout -q --detach FETCH_HEAD \
    && git submodule update --init --depth 1 wasm/libcurl-wasm wasm/zsign-wasm

RUN bun install --frozen-lockfile --ignore-scripts
RUN bun run build:wasm:dist && cd frontend && bun run build

FROM node:22.12.0-alpine

RUN apk add --no-cache jq tzdata

WORKDIR /app

COPY package.json /app/package.json
RUN npm install --omit=dev --no-audit --no-fund --ignore-scripts

COPY --from=build /src/frontend/dist/ /app/public/
COPY server.mjs /app/server.mjs
COPY rootfs /
COPY run.sh /run.sh

RUN chmod 755 /run.sh /etc/cont-init.d/20-folders.sh /etc/cont-init.d/99-run.sh

ENV NODE_ENV=production \
    PORT=3000

EXPOSE 3000

ENTRYPOINT ["/run.sh"]
