# Distributed Job Orchestration Platform with AI-Assisted Failure Analysis

A **production-inspired**, portfolio-grade backend for submitting, scheduling, distributing, executing, retrying, monitoring, and analyzing asynchronous jobs across worker processes.

## Status

Repository initialized. Application implementation starts at Milestone 1 (project setup).

## Stack (planned)

Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Redis, Celery, Docker Compose, pytest, GitHub Actions.

## Cursor skills

Project-specific AI mentor prompts live in [`.cursor/skills/`](.cursor/skills/README.md).

**Start here:** invoke `/project-mentor` or `@project-mentor` in Cursor.

## Roadmap (high level)

1. Project setup — FastAPI, Docker Compose, PostgreSQL, health endpoint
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
