"""Core configuration module."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Required
    anthropic_api_key: str
    database_url: str
    redis_url: str = "redis://localhost:6379/0"
    secret_key: str

    # Optional
    cors_origins: list[str] = ["http://localhost:3000"]
    default_ai_model: str = "claude-sonnet-4-20250514"
    max_chapters_per_project: int = 50
    max_chars_per_chapter: int = 200_000
    celery_concurrency: int = 4
    log_level: str = "INFO"

    # JWT
    access_token_expire_minutes: int = 60 * 24  # 24 hours
    refresh_token_expire_days: int = 30

    # Google OAuth (optional)
    google_client_id: str | None = None
    google_client_secret: str | None = None

    # Sentry (optional)
    sentry_dsn: str | None = None

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
