# Distributed Job Orchestration Platform with AI-Assisted Failure Analysis

A **production-inspired**, portfolio-grade backend for submitting, scheduling, distributing, executing, retrying, monitoring, and analyzing asynchronous jobs across worker processes.

## Status

**Milestone 4 complete** — cancel and retry endpoints with explicit lifecycle rules.

## Stack

Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Redis, Celery, Docker Compose, pytest, GitHub Actions.

## Quick start

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (or Docker Engine + Compose)

### Run locally

```bash
cp .env.example .env
docker compose up --build
```

Migrations run automatically on API startup (`alembic upgrade head`).

### Verify

```bash
curl http://localhost:8000/health
# {"status":"ok"}

# Create a job
curl -X POST http://localhost:8000/jobs \
  -H "Content-Type: application/json" \
  -d '{"type": "send_email", "payload": {"to": "user@example.com"}, "priority": 5}'

# List jobs (newest first)
curl "http://localhost:8000/jobs?limit=10"

# Get one job (replace UUID)
curl http://localhost:8000/jobs/{job_id}

# OpenAPI docs
open http://localhost:8000/docs
```

### Migrations (manual)

When running outside Docker:

```bash
pip install -r requirements.txt
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/job_orchestrator
alembic upgrade head
alembic downgrade -1   # roll back one revision
```

### Stop

```bash
docker compose down
```

## API

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/jobs` | Create a job (starts as `pending`) |
| `GET` | `/jobs` | List jobs with optional `status`, `limit`, `offset` |
| `GET` | `/jobs/{job_id}` | Get a single job |
| `POST` | `/jobs/{job_id}/cancel` | Cancel a `pending` or `running` job |
| `POST` | `/jobs/{job_id}/retry` | Retry a `failed` or `dead_letter` job |
| `GET` | `/health` | Liveness check |

**Create body:** `type` (required), `payload` (object, default `{}`), `priority` (default 0), `scheduled_at` (optional ISO datetime), `max_attempts` (default 3).

**List query params:** `status` (filter), `limit` (1–100, default 50), `offset` (default 0). Response includes `items`, `total`, `limit`, `offset`.

**Errors:** `404` if job not found; `409` for invalid state transitions; `422` for validation failures.

### Job lifecycle (Milestone 4)

| Action | Allowed from | Result |
|--------|--------------|--------|
| Cancel | `pending`, `running` | → `cancelled`; clears lock fields; sets `finished_at` |
| Retry | `failed`, `dead_letter` | → `pending`; resets `attempt_count` to 0; clears error fields |

Transition rules live in [`app/services/job_lifecycle.py`](app/services/job_lifecycle.py). Enforcement is in `JobService`.

## Database schema (Milestone 2)

### `jobs` table

| Column | Type | Notes |
|--------|------|-------|
| `id` | UUID | Primary key, `gen_random_uuid()` |
| `type` | varchar(128) | Worker routing key |
| `payload` | jsonb | Job input, default `{}` |
| `status` | varchar(32) | `pending`, `running`, `succeeded`, `failed`, `dead_letter`, `cancelled` |
| `priority` | int | Higher number = higher priority |
| `scheduled_at` | timestamptz | Not claimable until `<= now()` |
| `attempt_count` | int | Default 0 |
| `max_attempts` | int | Default 3 |
| `locked_by` | varchar(128) | Worker identity (nullable) |
| `locked_until` | timestamptz | Lock lease expiry (nullable) |
| `created_at` | timestamptz | |
| `updated_at` | timestamptz | |
| `started_at` | timestamptz | Set when job starts |
| `finished_at` | timestamptz | Set on terminal states |
| `error_message` | text | Last failure message |
| `failure_category` | varchar(64) | Populated in Milestone 10 |

**Indexes:** partial index on pending jobs for worker claiming (`priority DESC, scheduled_at ASC, created_at ASC`); `(status, created_at)` for listing.

## Project layout

```text
app/
  api/routes/   # HTTP route handlers (health, jobs)
  core/         # Configuration
  db/           # Engine, session, get_db dependency
  models/       # SQLAlchemy ORM (Job)
  schemas/      # Pydantic request/response DTOs
  services/     # Business logic (JobService, job_lifecycle)
  repositories/ # Database access
alembic/
  versions/     # Database migrations
scripts/
  verify_m4.py  # Manual lifecycle verification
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

## Roadmap

1. ~~Project setup — FastAPI, Docker Compose, PostgreSQL, health endpoint~~
2. ~~Database model — Job table, Alembic migration~~
3. ~~Basic REST API — create, get, list jobs~~
4. ~~Job lifecycle — cancel, retry~~
5. Worker MVP — Redis + Celery
6. PostgreSQL locking — `FOR UPDATE SKIP LOCKED`
7. Retry + dead-letter
8. Priority + scheduling
9. Testing
10. AI failure analysis
11. Observability
12. README + architecture diagram
13. Optional dashboard
