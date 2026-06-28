"""Job lifecycle state transition rules (Milestone 4).

Decisions (confirmed per project plan):
- Cancel: allowed from pending or running; clears lock fields; sets finished_at.
- Cancel running jobs: yes (worker should respect cancelled status on next check).
- Retry: allowed from failed or dead_letter only; resets to pending.
- Retry from succeeded/cancelled/pending/running: 409 Conflict.
- Manual retry resets attempt_count to 0 and clears error fields.
"""

from app.models.job import JobStatus

CANCELLABLE_STATUSES: frozenset[JobStatus] = frozenset(
    {JobStatus.PENDING, JobStatus.RUNNING}
)

RETRYABLE_STATUSES: frozenset[JobStatus] = frozenset(
    {JobStatus.FAILED, JobStatus.DEAD_LETTER}
)


def can_cancel(status: JobStatus) -> bool:
    return status in CANCELLABLE_STATUSES


def can_retry(status: JobStatus) -> bool:
    return status in RETRYABLE_STATUSES
