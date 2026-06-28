# Cursor Skills — Distributed Job Orchestration Platform

Reusable AI prompts for building a **production-inspired** backend system for submitting, scheduling, distributing, executing, retrying, monitoring, and analyzing asynchronous jobs across worker processes.

**Project:** Distributed Job Orchestration Platform with AI-Assisted Failure Analysis

**Stack:** Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Redis, Celery, Docker Compose, pytest, GitHub Actions

These skills guide implementation step by step. They do **not** contain application code.

**Workflow (preferred):** Use **`project-mentor`** for everything — it **implements drudgery** (Docker, CRUD, config, scaffolding) and **guides you through high-value work** (state machines, locking, retries, test design). Use `milestone-runner` as an optional alias with a stricter delivery checklist. Planning-only (no code) when starting the project or re-grounding scope.

---

## How to use

### Invoke a skill

| Method | Example |
|--------|---------|
| Slash command | `/project-mentor` |
| @ mention | `@project-mentor` in chat |
| Agent auto-discovery | Agent picks a skill based on its `description` when relevant |

### Recommended usage order

1. **`project-mentor`** — Default skill. Planning-only at project start; then per milestone: teach → you decide hard parts → AI implements drudgery → AI guides you on important logic.
2. **`milestone-runner`** — Optional. Same hybrid split, stricter milestone deliverable checklist.
3. **`architecture-review`** — Before adding workers, locking, retries, or AI layer.
4. **`test-writer`** — After API or lifecycle features land; add tests gradually.
5. **`debug-helper`** — When something breaks; smallest fix only.
6. **`readme-writer`** — After major milestones; keep README recruiter-ready.
7. **`ai-failure-analysis`** — When designing the AI failure layer (late milestone).
8. **`code-quality-review`** — Periodic senior review of the codebase.
9. **`resume-bullets`** — After the project is complete; honest bullets only.

---

## When to use which skill

| Skill | Use when |
|-------|----------|
| `project-mentor` | Default — plan, teach, implement drudgery, guide high-value (one milestone at a time) |
| `milestone-runner` | Same as mentor with explicit milestone delivery checklist |
| `debug-helper` | Errors, test failures, Docker/DB/Celery issues |
| `architecture-review` | Before adding complexity (workers, locking, AI) |
| `test-writer` | Adding or expanding pytest coverage |
| `readme-writer` | Updating project documentation for recruiters/interviewers |
| `ai-failure-analysis` | Designing rules-first failure classification and LLM integration |
| `code-quality-review` | Reviewing readability, correctness, and maintainability |
| `resume-bullets` | Project done; need 3–5 resume bullets without exaggeration |

---

## Project domain (reference)

### Job fields

`id`, `type`, `payload`, `status`, `priority`, `scheduled_at`, `attempt_count`, `max_attempts`, `locked_by`, `locked_until`, `created_at`, `updated_at`, `started_at`, `finished_at`, `error_message`, `failure_category`

### Job statuses

`pending`, `running`, `succeeded`, `failed`, `dead_letter`, `cancelled`

### Core API endpoints

- `POST /jobs`
- `GET /jobs`
- `GET /jobs/{job_id}`
- `POST /jobs/{job_id}/cancel`
- `POST /jobs/{job_id}/retry`
- `GET /health`

### Worker behavior

Fetch next eligible pending job → respect `scheduled_at` and priority → lock safely → mark running → process → success or failure → retry if attempts remain → dead-letter after max attempts.

### Locking

PostgreSQL row-level locking: `FOR UPDATE SKIP LOCKED`

### AI failure categories (later milestone)

`dependency_timeout`, `auth_error`, `validation_error`, `transient_network_error`, `business_logic_error`, `unknown`

---

## Folder structure

```text
.cursor/skills/
├── README.md
├── project-mentor/SKILL.md
├── milestone-runner/SKILL.md
├── debug-helper/SKILL.md
├── architecture-review/SKILL.md
├── test-writer/SKILL.md
├── readme-writer/SKILL.md
├── ai-failure-analysis/SKILL.md
├── code-quality-review/SKILL.md
└── resume-bullets/SKILL.md
```

Each skill folder contains a `SKILL.md` with YAML frontmatter (`name`, `description`) and a ready-to-use prompt body.
