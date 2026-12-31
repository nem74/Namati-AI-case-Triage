"""Celery worker and background jobs. Redis carries the jobs and stores results."""

from celery import Celery

from app.config import REDIS_URL

celery_app = Celery("triage", broker=REDIS_URL, backend=REDIS_URL)
celery_app.conf.update(
    result_expires=3600,
    broker_connection_retry_on_startup=True,
)


@celery_app.task(name="ping")
def ping() -> str:
    """Sample job that proves the backend, Redis and the worker are connected."""
    return "pong"
