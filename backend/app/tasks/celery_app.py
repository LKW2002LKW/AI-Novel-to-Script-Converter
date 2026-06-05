"""Celery application configuration."""

from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "ai_script_studio",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=["app.tasks.conversion_tasks"],
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_soft_time_limit=300,
    task_track_started=True,
    worker_prefetch_multiplier=1,
    task_acks_late=True,
)
