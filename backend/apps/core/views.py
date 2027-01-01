"""A health page and a sample background job.

These are plain Django views, so they are public and always return JSON, also in a browser.
"""

import logging

import redis
from celery.result import AsyncResult
from django.conf import settings
from django.db import Error, connection
from django.http import HttpRequest, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from apps.core.tasks import ping

logger = logging.getLogger(__name__)


def check_database() -> bool:
    """Return whether the database answers a simple query."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        return True
    except Error:
        logger.exception("Database check failed")
        return False


def check_redis() -> bool:
    """Return whether Redis answers a ping."""
    try:
        with redis.Redis.from_url(
            settings.REDIS_URL, socket_connect_timeout=3, socket_timeout=3
        ) as client:
            return bool(client.ping())
    except redis.RedisError:
        logger.exception("Redis check failed")
        return False


@require_GET
def health(request: HttpRequest) -> JsonResponse:
    """Report each dependency separately. Returns 503 if either is down."""
    database_ok = check_database()
    redis_ok = check_redis()
    healthy = database_ok and redis_ok
    return JsonResponse(
        {
            "status": "ok" if healthy else "error",
            "database": "ok" if database_ok else "error",
            "redis": "ok" if redis_ok else "error",
        },
        status=200 if healthy else 503,
    )


@csrf_exempt
@require_POST
def start_ping(request: HttpRequest) -> JsonResponse:
    """Queue the ping job for the worker."""
    return JsonResponse({"job_id": ping.delay().id}, status=202)


@require_GET
def get_ping(request: HttpRequest, job_id: str) -> JsonResponse:
    """Show the job's state. An unknown job id also shows as PENDING."""
    job = AsyncResult(job_id)
    return JsonResponse({"state": job.state, "result": job.result if job.successful() else None})
