"""Background jobs for the core app."""

from celery import shared_task


@shared_task(name="ping")
def ping() -> str:
    """Sample job that proves the backend, Redis and the worker are connected."""
    return "pong"
