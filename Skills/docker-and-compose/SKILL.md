---
name: docker-and-compose
description: Production containerization patterns, multi-stage Dockerfiles, Docker Compose orchestrations, non-root security hardening, and cache optimization.
aliases:
  - docker
  - dockerfile
  - docker-compose
  - containerization
category: "03 - Database & Migrations"
tags:
  - agent-skill
  - docker
  - containers
  - devops
  - stage-3
---

# Docker & Docker Compose Production Craft

Production-grade containerization standards for modern web applications, microservices, and databases. Designed for minimal image sizes, rapid layer caching, non-root security, and deterministic local development.

---

## Core Rules & Anti-Patterns

1. **Always Use Multi-Stage Builds**:
   - Separate build-time dependencies (compilers, devDependencies, header files) from runtime artifacts.
   - Use minimal runtime base images (`alpine`, `distroless`, or `-slim`).
2. **Never Run as Root**:
   - Explicitly create and switch to a non-privileged user (`USER appuser` or `USER node` / `USER nonroot`).
3. **Optimize Docker Layer Caching**:
   - Copy dependency manifests (`package.json`, `pnpm-lock.yaml`, `pyproject.toml`, `uv.lock`, `go.mod`) and install dependencies *before* copying application source code.
4. **Always Provide a `.dockerignore`**:
   - Exclude `.git`, `node_modules`, `.venv`, `.env*`, `__pycache__`, build artifacts, and test coverage reports.
5. **Always Configure Health Checks**:
   - Add native `HEALTHCHECK` directives in Dockerfile and Compose services to enable zero-downtime restarts.

---

## Reference Architectures

### 1. Production Node.js / Next.js Multi-Stage Dockerfile (Node 22/24/26 LTS)

```dockerfile
# Stage 1: Base setup
FROM node:24-alpine AS base
RUN apk add --no-cache libc6-compat
WORKDIR /app

# Stage 2: Install dependencies
FROM base AS deps
COPY package.json pnpm-lock.yaml* ./
RUN corepack enable pnpm && pnpm install --frozen-lockfile

# Stage 3: Build application
FROM base AS builder
COPY --from=deps /app/node_modules ./node_modules
COPY . .
ENV NEXT_TELEMETRY_DISABLED=1
RUN corepack enable pnpm && pnpm build

# Stage 4: Production runner
FROM node:24-alpine AS runner
WORKDIR /app
ENV NODE_ENV=production
ENV PORT=3000

# Security: non-root user
RUN addgroup --system --gid 1001 nodejs && \
    adduser --system --uid 1001 nextjs

COPY --from=builder /app/public ./public
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static

USER nextjs
EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://localhost:3000/api/health || exit 1

CMD ["node", "server.js"]
```

### 2. Production Python / FastAPI Dockerfile (Python 3.13/3.14 + uv)

```dockerfile
FROM ghcr.io/astral-sh/uv:python3.13-bookworm-slim AS builder
WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy

COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project --no-dev

COPY . .
RUN uv sync --locked --no-dev

FROM python:3.13-slim-bookworm AS runner
WORKDIR /app
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/app/.venv/bin:$PATH"

RUN useradd -m -u 1001 appuser
COPY --from=builder --chown=appuser:appuser /app /app

USER appuser
EXPOSE 8000

HEALTHCHECK --interval=15s --timeout=3s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "2"]
```

### 3. Local Development `compose.yaml`

```yaml
services:
  app:
    build:
      context: .
      dockerfile: Dockerfile.dev
    ports:
      - "3000:3000"
    environment:
      - DATABASE_URL=postgres://postgres:postgres@db:5432/app_dev
    volumes:
      - .:/app
      - /app/node_modules
    depends_on:
      db:
        condition: service_healthy

  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: app_dev
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      timeout: 5s
      retries: 5

volumes:
  pgdata:
```

---

## Connected Skills

- [[Skills/modern-python/SKILL|modern-python]] -- Modern uv, pyproject.toml, and PEP 735 dependency groups
- [[Skills/database-migrations/SKILL|database-migrations]] -- Run migrations against containerized databases safely
- [[Skills/kubernetes-manifests/SKILL|kubernetes-manifests]] -- Package container images for Kubernetes deployments
- [[Skills/supply-chain-risk-auditor/SKILL|supply-chain-risk-auditor]] -- Audit dependencies before baking production images
