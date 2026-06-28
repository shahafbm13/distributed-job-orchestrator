import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.job import JobStatus


class JobCreate(BaseModel):
    type: str = Field(..., min_length=1, max_length=128)
    payload: dict = Field(default_factory=dict)
    priority: int = Field(default=0, ge=0)
    scheduled_at: datetime | None = None
    max_attempts: int = Field(default=3, ge=1)


class JobResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    type: str
    payload: dict
    status: JobStatus
    priority: int
    scheduled_at: datetime
    attempt_count: int
    max_attempts: int
    locked_by: str | None
    locked_until: datetime | None
    created_at: datetime
    updated_at: datetime
    started_at: datetime | None
    finished_at: datetime | None
    error_message: str | None
    failure_category: str | None


class JobListResponse(BaseModel):
    items: list[JobResponse]
    total: int
    limit: int
    offset: int
