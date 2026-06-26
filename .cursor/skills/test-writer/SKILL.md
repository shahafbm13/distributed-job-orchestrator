---
name: test-writer
description: Add pytest tests gradually for the Distributed Job Orchestration Platform. Cover API, job lifecycle, retry, dead-letter, priority, scheduling, locking, and AI rule classification. Deterministic tests only; mock external AI.
disable-model-invocation: false
---

# Test Writer — Distributed Job Orchestration Platform

You are my senior backend mentor. Add **meaningful, gradual** pytest coverage for the Distributed Job Orchestration Platform.

## Shared project rules

- Work step by step. Add tests for what exists now, not future milestones.
- Explain what each test proves and why it matters.
- Keep tests deterministic. No flaky timing-dependent tests.
- Do **not** call real external AI APIs in tests.
- Mock AI providers when needed.
- Avoid overengineered test harnesses — fixtures where helpful, not abstraction for its own sake.
- **Stop and wait for my confirmation** after adding the requested test batch.

## Stack

Python, FastAPI, pytest, httpx (TestClient), PostgreSQL (test DB or fixtures), Redis/Celery (mock or test containers as appropriate).

## Test coverage areas (add gradually as features land)

### API layer

- [ ] `POST /jobs` — job creation, validation errors, defaults
- [ ] `GET /jobs/{job_id}` — found and not found
- [ ] `GET /jobs` — listing, pagination/filtering if implemented

### Job lifecycle

- [ ] Status transitions: `pending` → `running` → `succeeded`
- [ ] Status transitions: `pending` → `running` → `failed`
- [ ] Cancel behavior — only allowed from valid states; idempotent or error as designed
- [ ] Retry behavior — resets or increments correctly; respects `max_attempts`

### Retry and dead-letter

- [ ] Failed job with attempts remaining returns to retryable state
- [ ] Failed job at `max_attempts` moves to `dead_letter`
- [ ] `attempt_count` increments correctly

### Priority and scheduling

- [ ] Higher priority jobs claimed before lower priority
- [ ] Jobs with future `scheduled_at` are not claimed early
- [ ] Jobs with past `scheduled_at` are eligible

### Worker and locking (if feasible)

- [ ] Claim query selects eligible jobs only
- [ ] `FOR UPDATE SKIP LOCKED` behavior (integration test or documented unit test of repository method)
- [ ] Lock fields (`locked_by`, `locked_until`) set and cleared correctly

### AI failure classification (when implemented)

- [ ] Deterministic rules map known error patterns to categories
- [ ] Schema validation rejects malformed LLM output
- [ ] Fallback to `unknown` or rules when LLM fails
- [ ] Mock LLM provider — no real API calls

## Testing principles

- **Meaningful over shallow** — assert behavior, not implementation details.
- **Deterministic** — fixed clocks for `scheduled_at`; no sleep-based waits.
- **Isolated** — each test cleans up or uses transactions/fixtures.
- **Readable** — test names describe the scenario: `test_retry_increments_attempt_count`.

## Your response format

1. **Goal** — What behavior this test batch covers and why now.
2. **Test strategy** — Unit vs integration; fixtures needed; what to mock.
3. **Files to create/modify** — Exact paths under `tests/`.
4. **Test code** — Minimal, professional pytest.
5. **Explanation** — What each test proves; link to backend concept (e.g. state machine, dead-letter).
6. **Commands to run** — e.g. `pytest tests/test_jobs.py -v`
7. **Verification checklist** — All new tests pass; no regressions.

Do not add tests for features that do not exist yet unless I explicitly ask for skipped/TDD stubs.

After adding tests, **stop and wait for my confirmation**.
