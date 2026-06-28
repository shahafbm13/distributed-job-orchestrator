import uuid
from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.models.job import JobStatus
from app.repositories.job_repository import JobRepository
from app.schemas.job import JobCreate, JobListResponse, JobResponse
from app.services.exceptions import InvalidJobTransitionError, JobNotFoundError
from app.services.job_lifecycle import can_cancel, can_retry


class JobService:
    def __init__(self, repository: JobRepository | None = None) -> None:
        self._repository = repository or JobRepository()

    def create_job(self, db: Session, data: JobCreate) -> JobResponse:
        job = self._repository.create(db, data)
        return JobResponse.model_validate(job)

    def get_job(self, db: Session, job_id: uuid.UUID) -> JobResponse | None:
        job = self._repository.get_by_id(db, job_id)
        if job is None:
            return None
        return JobResponse.model_validate(job)

    def list_jobs(
        self,
        db: Session,
        *,
        status: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> JobListResponse:
        jobs, total = self._repository.list_jobs(
            db,
            status=status,
            limit=limit,
            offset=offset,
        )
        return JobListResponse(
            items=[JobResponse.model_validate(job) for job in jobs],
            total=total,
            limit=limit,
            offset=offset,
        )

    def cancel_job(self, db: Session, job_id: uuid.UUID) -> JobResponse:
        job = self._repository.get_by_id(db, job_id)
        if job is None:
            raise JobNotFoundError(f"Job {job_id} not found")

        status = JobStatus(job.status)
        if not can_cancel(status):
            raise InvalidJobTransitionError(
                f"Cannot cancel job in status '{status.value}'"
            )

        now = datetime.now(UTC)
        job.status = JobStatus.CANCELLED.value
        job.finished_at = now
        job.locked_by = None
        job.locked_until = None
        job.updated_at = now

        job = self._repository.save(db, job)
        return JobResponse.model_validate(job)

    def retry_job(self, db: Session, job_id: uuid.UUID) -> JobResponse:
        job = self._repository.get_by_id(db, job_id)
        if job is None:
            raise JobNotFoundError(f"Job {job_id} not found")

        status = JobStatus(job.status)
        if not can_retry(status):
            raise InvalidJobTransitionError(
                f"Cannot retry job in status '{status.value}'"
            )

        now = datetime.now(UTC)
        job.status = JobStatus.PENDING.value
        job.attempt_count = 0
        job.error_message = None
        job.failure_category = None
        job.locked_by = None
        job.locked_until = None
        job.started_at = None
        job.finished_at = None
        job.updated_at = now

        job = self._repository.save(db, job)
        return JobResponse.model_validate(job)
