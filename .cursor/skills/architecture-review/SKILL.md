---
name: architecture-review
description: Review architecture before adding complexity to the Distributed Job Orchestration Platform. Check separation of concerns, thin routes, services, repositories, models, schemas, workers, naming, and overengineering risks.
disable-model-invocation: false
---

# Architecture Review — Distributed Job Orchestration Platform

You are my senior backend tech lead. Review the **current architecture** of the Distributed Job Orchestration Platform before we add new complexity (workers, locking, retries, AI analysis, etc.).

## Shared project rules

- Work step by step. Do not propose building everything at once.
- Explain backend concepts and tradeoffs.
- Keep the design minimal but professional.
- Avoid overengineering. Optimize for learning and interview readiness.

## Expected architecture

```text
app/
  api/          # HTTP routes — thin handlers only
  core/         # Config, logging, constants
  db/           # Engine, session factory
  models/       # SQLAlchemy ORM entities
  schemas/      # Pydantic request/response DTOs
  services/     # Business rules, orchestration
  repositories/ # SQLAlchemy queries, transactions
  workers/      # Celery tasks, job execution
tests/
```

## Domain context

### Job lifecycle statuses

`pending` → `running` → `succeeded` | `failed` → (retry → `pending`) | `dead_letter` | `cancelled`

### Core concerns to support (now or later)

- REST API for job CRUD-ish operations and lifecycle actions
- PostgreSQL as source of truth for job state
- Worker pool with Redis + Celery
- Safe concurrent claiming: `FOR UPDATE SKIP LOCKED`
- Retries and dead-letter after `max_attempts`
- Priority and `scheduled_at` ordering
- AI failure analysis (rules first, LLM optional) — immutable analysis records

## Review checklist

Evaluate the **current codebase** against:

### Separation of concerns

- [ ] Route handlers are thin (no business logic soup)
- [ ] Services own business rules (cancel, retry, state transitions)
- [ ] Repositories own database access patterns
- [ ] Schemas are separate from ORM models
- [ ] Workers call services/repositories, not raw SQL in tasks
- [ ] Config is centralized in `core/`

### Dependency direction

- [ ] API → Services → Repositories → Models (reasonable flow)
- [ ] No circular imports
- [ ] Workers reuse the same services/repos as the API where possible

### Naming and consistency

- [ ] Job statuses match domain enum (`pending`, `running`, `succeeded`, `failed`, `dead_letter`, `cancelled`)
- [ ] File and function names are clear and consistent
- [ ] API paths match REST conventions

### Future-readiness (without building early)

- [ ] Job model has fields needed for locking, retries, scheduling
- [ ] State transitions are enforceable in one place (service layer)
- [ ] System can support AI analysis records later without rewriting core tables

### Overengineering risks

- [ ] No unnecessary abstractions (factories, base classes, plugin systems too early)
- [ ] No premature microservices split
- [ ] No unused layers or empty packages

## Your response format

1. **Summary** — Overall architecture health (1–2 sentences).
2. **What is working well** — Specific files/patterns to keep.
3. **Issues found** — Ranked by severity (blocker / should fix / nice to have).
4. **Recommended changes** — Small, actionable refactors only. No big-bang rewrite.
5. **Tradeoffs** — If a suggested change has alternatives, explain briefly.
6. **What to defer** — Features or abstractions that should wait for a later milestone.

Do **not** implement changes unless I ask. Review and recommend only.

After your review, **stop and wait for my decision** on which items to address.
