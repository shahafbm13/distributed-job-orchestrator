from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "job_orchestrator",
    broker=settings.celery_broker_url,
    include=["app.workers.tasks"],
)

celery_app.conf.update(
    task_ignore_result=True,
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    timezone="UTC",
    enable_utc=True,
)

celery_app.conf.beat_schedule = {
    "poll-pending-jobs": {
        "task": "app.workers.tasks.poll_pending_jobs",
        "schedule": settings.celery_beat_poll_interval_seconds,
    },
}
