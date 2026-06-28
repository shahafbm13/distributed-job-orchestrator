from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "Distributed Job Orchestrator"
    debug: bool = False
    database_url: str = "postgresql://postgres:postgres@localhost:5432/job_orchestrator"

    redis_url: str = "redis://localhost:6379/0"
    celery_broker_url: str = "redis://localhost:6379/0"
    celery_beat_poll_interval_seconds: float = 10.0
    celery_beat_poll_batch_size: int = 10


settings = Settings()
