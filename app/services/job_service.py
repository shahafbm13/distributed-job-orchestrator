import uuid

from sqlalchemy.orm import Session

from app.repositories.job_repository import JobRepository
from app.schemas.job import JobCreate, JobListResponse, JobResponse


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
