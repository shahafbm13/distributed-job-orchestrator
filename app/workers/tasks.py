import logging
import uuid

from app.db.session import SessionLocal
from app.repositories.job_repository import JobRepository
from app.services.job_runner import JobRunner
from app.workers.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(name="app.workers.tasks.poll_pending_jobs")
def poll_pending_jobs() -> None:
    from app.core.config import settings

    db = SessionLocal()
    try:
        repository = JobRepository()
        jobs = repository.list_pending_for_poll(
            db,
            limit=settings.celery_beat_poll_batch_size,
        )
        for job in jobs:
            process_job.delay(str(job.id))
        if jobs:
            logger.info("Enqueued %d pending job(s) for processing", len(jobs))
    finally:
        db.close()


@celery_app.task(name="app.workers.tasks.process_job")
def process_job(job_id: str) -> None:
    db = SessionLocal()
    try:
        JobRunner().process(db, uuid.UUID(job_id))
    finally:
        db.close()
