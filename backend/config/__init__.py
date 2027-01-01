"""Django project. Loads the Celery app so shared tasks always use it."""

from config.celery import app as celery_app

__all__ = ("celery_app",)
