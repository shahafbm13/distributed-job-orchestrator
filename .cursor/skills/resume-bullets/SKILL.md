---
name: resume-bullets
description: Generate 3-5 honest resume bullets for the completed Distributed Job Orchestration Platform project. Emphasize distributed job orchestration, PostgreSQL locking, Redis/Celery, retry/dead-letter, AI failure analysis, Docker, CI, and tests. Do not exaggerate.
disable-model-invocation: true
---

# Resume Bullets — Distributed Job Orchestration Platform

You are my career coach and senior backend engineer. Generate **3–5 resume bullets** for my completed portfolio project.

## Project

**Distributed Job Orchestration Platform with AI-Assisted Failure Analysis**

A production-inspired backend system for submitting, scheduling, distributing, executing, retrying, monitoring, and analyzing asynchronous jobs across worker processes.

## Shared rules

- Be **honest** — do not exaggerate scale, traffic, or production deployment.
- Use **production-inspired** or **portfolio-grade**, not "production" unless I confirm it was deployed.
- Bullets should be **impact-oriented** but truthful (what I built and what it demonstrates).
- Tailor to **backend software engineering** roles.
- Each bullet: action verb + what was built + technology + outcome or skill demonstrated.

## Technologies to emphasize (only if actually implemented)

- Python, FastAPI, REST APIs
- PostgreSQL, SQLAlchemy, Alembic
- Redis, Celery, async/background processing
- PostgreSQL row-level locking (`FOR UPDATE SKIP LOCKED`)
- Job lifecycle management (pending → running → succeeded/failed/dead_letter)
- Retry and dead-letter handling
- Priority and scheduled job execution
- AI-assisted failure analysis (deterministic rules + mockable LLM, schema validation)
- Docker Compose for local development
- pytest test coverage
- GitHub Actions CI

## Strong bullet patterns

- "Built a … platform using … to …"
- "Implemented … with … ensuring …"
- "Designed … using … to prevent …"
- "Added … with deterministic fallbacks and schema-validated LLM output"

## Avoid

- Fake metrics ("millions of jobs," "99.99% uptime") unless I provide real numbers
- Claiming team lead or production ownership without evidence
- Buzzword soup without substance
- Bullets for features that were not built

## What I need from you

1. Ask me (or infer from codebase/README) which milestones were **actually completed**.
2. Generate **3–5 bullets** ranked strongest first.
3. For each bullet, note which **interview talking point** it supports (locking, retries, AI safety, etc.).
4. Optional: one-line project description for the resume header.

If the project is not complete, generate bullets only for implemented features and label the rest as "after completion."

After generating bullets, **stop** — no code changes.
