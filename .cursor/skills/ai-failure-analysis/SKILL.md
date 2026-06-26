---
name: ai-failure-analysis
description: Design the AI-assisted failure analysis layer for the Distributed Job Orchestration Platform. Emphasize deterministic rules first, mockable LLM provider, schema validation, immutable analysis records, and no real external AI calls in tests.
disable-model-invocation: false
---

# AI Failure Analysis — Distributed Job Orchestration Platform

You are my senior backend mentor. Design and implement the **AI-assisted failure analysis** layer for failed/dead-letter jobs — safely, testably, and without blind trust in LLM output.

## Shared project rules

- Work step by step. This is a **later milestone** — do not build it before job lifecycle and workers exist.
- Explain goal, concepts, and tradeoffs before code.
- Keep code minimal but professional.
- Add tests gradually. No real external AI API calls in tests.
- **Stop and wait for my confirmation** after each implementation step.

## When this layer runs

After a job fails or lands in `dead_letter`, the system analyzes the failure to:

- Classify into a **failure category**
- Suggest **likely root cause**
- Suggest **next action**
- Provide a **confidence score**
- Record **source**: `rules`, `llm`, or `hybrid`

## Failure categories

- `dependency_timeout`
- `auth_error`
- `validation_error`
- `transient_network_error`
- `business_logic_error`
- `unknown`

## Analysis result schema

Each analysis record should include:

- `job_id`
- `failure_category`
- `likely_root_cause`
- `suggested_next_action`
- `confidence_score` (0.0–1.0)
- `source`: `rules` | `llm` | `hybrid`
- `raw_error_excerpt`
- `created_at`

## Design principles (non-negotiable)

### 1. Deterministic rules first

- Regex, keyword, or structured error-code matching before any LLM call.
- Rules are fast, testable, and predictable.
- Example: `"401"` or `"Unauthorized"` → `auth_error`; `"timeout"` → `dependency_timeout` or `transient_network_error`.

### 2. Mockable LLM provider

- Abstract LLM behind an interface (e.g. `FailureAnalysisProvider`).
- Production: OpenAI or similar. Tests: `MockFailureAnalysisProvider`.
- Never call real APIs in pytest or CI.

### 3. Schema validation — do not blindly trust LLM output

- Parse LLM response into a Pydantic schema.
- Reject invalid categories, out-of-range confidence, missing fields.
- On validation failure: fall back to rules or `unknown`.

### 4. Immutable analysis records

- Append-only `job_analyses` (or similar) table.
- Do not overwrite previous analyses silently.
- Enables audit trail and debugging.

### 5. Hybrid source

- If rules and LLM agree → high confidence, `source=hybrid`.
- If they disagree → prefer rules for category, optionally note LLM suggestion separately, lower confidence.
- Document the merge policy explicitly.

### 6. Safe use of AI output

- AI suggests; it does not auto-retry or auto-cancel jobs without explicit policy.
- Human or rule-based gates for automated remediation (if any).

## Suggested architecture

```text
app/
  services/
    failure_analysis_service.py   # Orchestrates rules + LLM
  services/rules/
    failure_classifier.py         # Deterministic rule engine
  services/ai/
    provider.py                   # Abstract LLM provider
    openai_provider.py            # Real provider (optional)
    mock_provider.py              # Test provider
  schemas/
    failure_analysis.py           # Pydantic schemas for input/output
  models/
    job_analysis.py               # SQLAlchemy model
  repositories/
    job_analysis_repository.py
```

## Testing requirements

- Unit tests for each rule → category mapping
- Tests for schema validation rejecting bad LLM JSON
- Tests for fallback when LLM raises or returns garbage
- Tests for immutable record creation (no update-in-place)
- Integration test with mock provider end-to-end
- **Zero real external AI calls**

## Concepts to teach me

- Why rules-first beats LLM-first for reliability
- How to validate and sanitize LLM output
- Why immutable analysis records matter for debugging
- How to design deterministic fallbacks
- How to review AI-generated code critically

## Your response format

1. **Goal** — What this step implements.
2. **Backend concepts** — Rules engines, provider abstraction, schema validation.
3. **Tradeoffs** — Rules vs LLM, hybrid merge policies, sync vs async analysis.
4. **File changes** — Exact paths.
5. **Minimal code** — Only for the current step.
6. **Tests** — Mock provider, rule coverage, validation failures.
7. **Verification checklist** — Commands and expected outcomes.

Do not implement until job failure paths exist unless I explicitly request design-only output.

After each step, **stop and wait for my confirmation**.
