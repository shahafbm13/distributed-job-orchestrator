"""Worker execution logic — Milestone 5."""

import logging
import time
import uuid
from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.models.job import JobStatus
from app.repositories.job_repository import JobRepository

logger = logging.getLogger(__name__)


class JobRunner:
    def __init__(self, repository: JobRepository | None = None) -> None:
        self._repository = repository or JobRepository()

    def process(self, db: Session, job_id: uuid.UUID) -> None:
        job = self._repository.get_by_id(db, job_id)
        if job is None:
            logger.warning("Job %s not found", job_id)
            return

        if job.status != JobStatus.PENDING.value:
            return

        now = datetime.now(UTC)
        job.status = JobStatus.RUNNING.value
        job.started_at = now
        job.updated_at = now
        job = self._repository.save(db, job)

        logger.info(
            "Processing job %s type=%s payload=%s",
            job.id,
            job.type,
            job.payload,
        )
        time.sleep(1)

        job = self._repository.get_by_id(db, job_id)
        if job is None:
            logger.warning("Job %s disappeared after start", job_id)
            return

        if job.status == JobStatus.CANCELLED.value:
            logger.info("Job %s was cancelled during processing", job_id)
            return

        now = datetime.now(UTC)
        job.status = JobStatus.SUCCEEDED.value
        job.finished_at = now
        job.updated_at = now
        self._repository.save(db, job)

        logger.info("Job %s completed successfully", job_id)
