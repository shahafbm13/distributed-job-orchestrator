# Distributed Job Orchestration Platform with AI-Assisted Failure Analysis

A **production-inspired**, portfolio-grade backend for submitting, scheduling, distributing, executing, retrying, monitoring, and analyzing asynchronous jobs across worker processes.

## Status

**Milestone 1 complete** — FastAPI app, Docker Compose, PostgreSQL, health endpoint.

## Stack

Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Redis, Celery, Docker Compose, pytest, GitHub Actions.

## Quick start (Milestone 1)

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (or Docker Engine + Compose)

### Run locally

```bash
# Optional: copy environment template (Compose sets DATABASE_URL for the api service)
cp .env.example .env

docker compose up --build
```

### Verify

```bash
curl http://localhost:8000/health
# {"status":"ok"}

# OpenAPI docs
open http://localhost:8000/docs
```

### Stop

```bash
docker compose down
```

## Project layout

```text
app/
  api/routes/   # HTTP route handlers
  core/         # Configuration
```

## Cursor skills

Project-specific AI mentor prompts live in [`.cursor/skills/`](.cursor/skills/README.md).

**Start here:** invoke `/project-mentor` or `@project-mentor` in Cursor.

## How to build (learning workflow)

| Kind of work | Examples | Who does it |
|--------------|----------|-------------|
| **Drudgery** | Docker, scaffolding, CRUD routes, Alembic ceremony, README commands | AI generates; you verify |
| **High-value** | State machine, `SKIP LOCKED`, retry policy, scheduling order, test scenarios | You whiteboard/decide; AI implements to spec |
| **Gray zone** | SQLAlchemy model, repository queries, Celery config | AI drafts; you review deeply |

Before milestones with concurrency or lifecycle logic (4+), sketch the state diagram or locking flow first. Full per-milestone split lives in [`.cursor/skills/project-mentor/SKILL.md`](.cursor/skills/project-mentor/SKILL.md).

## Roadmap

1. ~~Project setup — FastAPI, Docker Compose, PostgreSQL, health endpoint~~
2. Database model — Job table, Alembic migration
3. Basic REST API — create, get, list jobs
4. Job lifecycle — cancel, retry
5. Worker MVP — Redis + Celery
6. PostgreSQL locking — `FOR UPDATE SKIP LOCKED`
7. Retry + dead-letter
8. Priority + scheduling
9. Testing
10. AI failure analysis
11. Observability
12. README + architecture diagram
13. Optional dashboard
