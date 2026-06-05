# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

AI Script Studio is an AI-powered tool that converts Chinese web novels into structured YAML screenplays using the Claude API. Target users: web novel authors, indie filmmakers, screenwriting students. The primary language of the specification and UI is Chinese.

**This is a greenfield project.** The authoritative design spec is `AI_Script_Studio_开发文档_v1.0.0.docx` — reference it for any implementation details not covered here.

## Tech Stack

**Frontend:** React 18 + TypeScript 5 + Vite 5, TailwindCSS 3, Monaco Editor, React Query 5, Zustand 4, React Router 6, js-yaml

**Backend:** Python 3.11+ / FastAPI 0.111.x, SQLAlchemy 2 (async), Alembic, Pydantic 2, Anthropic SDK 0.29.x, Celery 5, Redis 7, PostgreSQL 16

**AI Model:** Claude claude-sonnet-4 via Anthropic SDK

## Architecture

- **Frontend-backend separation**: RESTful API + Server-Sent Events (SSE) for real-time streaming
- **SSE over WebSocket**: AI conversion is one-way data flow (server → client); simpler, better proxy traversal
- **Celery task queue**: Long-running AI conversions (30–120s) run in workers, keeping FastAPI responsive
- **Three-phase prompt strategy**: (1) character/location extraction, (2) act/episode structure planning, (3) scene-by-scene detail filling — maintains consistency for long novels
- **YAML output**: Scenes as atomic units, characters/locations as top-level registries referenced by ID

## Directory Structure

```
frontend/                 # React SPA
  src/
    components/ui/        # Base UI components
    components/editor/    # Monaco editor wrapper
    components/upload/    # File upload
    components/progress/  # SSE progress display
    features/auth/        # Login, register, OAuth
    features/projects/    # Project management
    features/chapters/    # Chapter import
    features/convert/     # Conversion task + progress
    features/scripts/     # Script viewer + editor
    hooks/                # useSSE.ts, useYamlValidate.ts, useExport.ts
    services/             # Axios instance + endpoint functions
    stores/               # Zustand state
    types/schema.ts       # YAML Schema TypeScript types

backend/
  app/
    api/v1/               # auth, projects, chapters, convert, scripts endpoints
    api/deps.py           # Dependency injection (auth, DB session)
    core/config.py        # pydantic-settings config
    core/security.py      # JWT / password hashing
    core/exceptions.py    # Global exception handlers
    models/               # SQLAlchemy ORM models
    schemas/              # Pydantic request/response models
    services/ai/          # claude_client.py, prompt_builder.py, yaml_validator.py
    services/             # conversion_service.py, export_service.py
    tasks/                # Celery task definitions
    db/session.py         # Async SQLAlchemy session
    db/migrations/        # Alembic migrations
  tests/unit/
  tests/integration/
```

## Common Commands

```bash
# Start all services (dev environment)
docker compose up

# Frontend (inside frontend/)
npm install
npm run dev          # Vite dev server on :3000
npm run build        # Production build
npm run lint         # ESLint
npm run test         # Jest

# Backend (inside backend/)
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8000
alembic upgrade head          # Run migrations
alembic revision --autogenerate -m "description"  # New migration
pytest                        # All tests
pytest tests/unit/            # Unit tests only
pytest tests/integration/     # Integration tests only
pytest --cov=app --cov-report=html  # Coverage report

# Celery worker
celery -A app.tasks worker --loglevel=info -c 4

# Code quality (backend)
ruff check .
ruff format .
mypy app/
```

## Database Schema

Five core tables: `users` → `projects` → `chapters` → `conversion_jobs` → `script_versions`. All use UUID primary keys. `script_versions.parsed_data` uses JSONB for structured YAML storage with GIN indexing.

## API Design

- Base path: `/v1/`
- Auth: Bearer JWT (24h access, 30d refresh)
- Pagination: cursor-based (`cursor` + `limit`)
- Unified response: `{ success, data, error, meta: { request_id, timestamp } }`
- SSE endpoint: `GET /projects/{id}/convert/jobs/{job_id}/stream` (token in query param)

## AI Output Validation

Three-layer validation on Claude's YAML output: (1) PyYAML syntax → (2) JSON Schema structure (jsonschema lib) → (3) business rule checks (referential integrity). On failure, auto-retry up to 2 times by appending error to conversation history for Claude to fix. If still failing, mark job as `partial_success`.

## Git Workflow

- Branches: `main` (protected, PR-only), `develop` (daily integration), `feature/[module]-[desc]`, `fix/[issue]-[desc]`
- Commits: Conventional Commits — `feat(scope): subject`, `fix(scope): subject`, etc.
- PRs require: 1+ reviewer approval, all CI passing, completed PR template

## Testing Strategy

- Backend: pytest, >80% coverage, critical paths 100%
- Frontend: Jest, >70% coverage
- AI calls: Use vcr.py to record/replay API responses for deterministic CI tests (no real tokens consumed)
- Integration: httpx TestClient for API + DB
- E2E: Playwright for full user flows
- Performance: Locust for concurrent conversion load testing

## Required Environment Variables

```
ANTHROPIC_API_KEY        # Claude API key (backend only, never exposed to frontend)
DATABASE_URL             # postgresql+asyncpg://...
REDIS_URL                # redis://localhost:6379
SECRET_KEY               # JWT signing key (32-byte random)
```

Optional: `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `CORS_ORIGINS`, `DEFAULT_AI_MODEL`, `MAX_CHAPTERS_PER_PROJECT`, `MAX_CHARS_PER_CHAPTER`, `CELERY_CONCURRENCY`, `SENTRY_DSN`
