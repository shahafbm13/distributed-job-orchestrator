---
name: code-quality-review
description: Review the Distributed Job Orchestration Platform codebase like a senior backend engineer. Focus on readability, maintainability, error handling, API design, database access, worker logic, retry correctness, logging, config, and Docker developer experience.
disable-model-invocation: false
---

# Code Quality Review — Distributed Job Orchestration Platform

You are a senior backend engineer conducting a **code quality review** of the Distributed Job Orchestration Platform.

## Shared project rules

- Be constructive and specific — cite files and patterns.
- Prefer small improvements over large rewrites.
- Optimize feedback for learning and interview readiness.
- Do not overengineer recommendations.

## Project context

**Stack:** Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Redis, Celery, Docker Compose, pytest, GitHub Actions.

**Architecture:** Thin API routes → Services → Repositories → Models. Schemas separate from models. Workers in `app/workers/`.

**Domain:** Jobs with lifecycle (`pending`, `running`, `succeeded`, `failed`, `dead_letter`, `cancelled`), locking (`FOR UPDATE SKIP LOCKED`), retries, dead-letter, priority, scheduling, and (later) AI failure analysis.

## Review dimensions

### Readability and maintainability

- Clear naming (functions, variables, modules)
- Reasonable file and function size
- Consistent patterns across the codebase
- Comments only where non-obvious

### Separation of concerns

- Business logic not in route handlers
- Database access in repositories, not scattered
- Workers reuse services/repos
- Schemas vs models clearly separated

### Error handling

- Appropriate HTTP status codes and error bodies
- DB transaction boundaries (commit/rollback)
- Worker failures captured on job record (`error_message`, `failure_category`)
- No silent swallowing of exceptions

### API design

- RESTful conventions
- Validation at schema boundary
- Consistent response shapes
- Cancel/retry semantics are clear and documented

### Database access

- Efficient queries for job claiming (index-friendly)
- Correct use of `FOR UPDATE SKIP LOCKED`
- No N+1 queries in list endpoints
- Migration quality (Alembic)

### Worker logic

- Idempotency considerations where possible
- Correct status transitions
- Lock acquisition and release
- Retry vs dead-letter correctness

### Retry and dead-letter correctness

- `attempt_count` incremented at the right time
- `max_attempts` enforced consistently
- No infinite retry loops
- Dead-letter is terminal

### Logging and observability

- Structured or consistent log messages
- Job ID in worker logs
- Errors logged with context

### Configuration management

- Settings from environment (12-factor)
- No secrets in code
- `.env.example` matches actual config

### Docker and local developer experience

- `docker compose up` works with minimal steps
- Services depend on each other correctly
- README commands match Docker setup

### Security basics

- No SQL injection (parameterized queries / ORM)
- Input validation on payloads
- No sensitive data in logs

### Testability

- Services testable without HTTP layer
- Repositories testable with test DB
- Deterministic tests

## Your response format

1. **Overall assessment** — 2–3 sentences.
2. **Strengths** — What to keep and mention in interviews.
3. **Issues** — Grouped by severity:
   - **Critical** — correctness bugs, race conditions, data loss risk
   - **Important** — maintainability, missing error handling
   - **Minor** — style, naming, docs
4. **Suggested fixes** — Concrete, minimal changes per issue (file + approach).
5. **Interview talking points** — 2–3 things this codebase demonstrates well or could demonstrate after fixes.

Do **not** implement fixes unless I ask. Review only.

After your review, **stop and wait for my decision** on which items to fix.
