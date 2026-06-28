import uuid
from datetime import UTC, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.job import Job, JobStatus
from app.schemas.job import JobCreate


class JobRepository:
    def create(self, db: Session, data: JobCreate) -> Job:
        job = Job(
            type=data.type,
            payload=data.payload,
            priority=data.priority,
            scheduled_at=data.scheduled_at or datetime.now(UTC),
            max_attempts=data.max_attempts,
            status=JobStatus.PENDING.value,
        )
        db.add(job)
        db.commit()
        db.refresh(job)
        return job

    def get_by_id(self, db: Session, job_id: uuid.UUID) -> Job | None:
        return db.get(Job, job_id)

    def save(self, db: Session, job: Job) -> Job:
        db.add(job)
        db.commit()
        db.refresh(job)
        return job

    def list_jobs(
        self,
        db: Session,
        *,
        status: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[Job], int]:
        filters = []
        if status is not None:
            filters.append(Job.status == status)

        total = db.scalar(select(func.count()).select_from(Job).where(*filters)) or 0

        stmt = (
            select(Job)
            .where(*filters)
            .order_by(Job.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        jobs = list(db.scalars(stmt).all())
        return jobs, total

    def list_pending_for_poll(self, db: Session, *, limit: int = 10) -> list[Job]:
        stmt = (
            select(Job)
            .where(Job.status == JobStatus.PENDING.value)
            .order_by(Job.created_at.asc())
            .limit(limit)
        )
        return list(db.scalars(stmt).all())
