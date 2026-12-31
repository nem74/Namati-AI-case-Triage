"""Backend API: a health page and a sample background job."""

import logging

import psycopg
import redis
from fastapi import FastAPI, Response

from app.config import DATABASE_URL, REDIS_URL
from app.worker import celery_app, ping

logger = logging.getLogger("uvicorn.error")

app = FastAPI(title="Namati AI Case Triage")


def check_database() -> bool:
    try:
        with psycopg.connect(DATABASE_URL, connect_timeout=3) as conn:
            conn.execute("SELECT 1")
        return True
    except psycopg.Error:
        logger.exception("Database check failed")
        return False


def check_redis() -> bool:
    try:
        with redis.Redis.from_url(
            REDIS_URL, socket_connect_timeout=3, socket_timeout=3
        ) as client:
            return bool(client.ping())
    except redis.RedisError:
        logger.exception("Redis check failed")
        return False


@app.get("/health")
def health(response: Response) -> dict[str, str]:
    """Report each dependency separately. Returns 503 if either is down."""
    database_ok = check_database()
    redis_ok = check_redis()
    healthy = database_ok and redis_ok
    if not healthy:
        response.status_code = 503
    return {
        "status": "ok" if healthy else "error",
        "database": "ok" if database_ok else "error",
        "redis": "ok" if redis_ok else "error",
    }


@app.post("/ping", status_code=202)
def start_ping() -> dict[str, str]:
    """Queue the ping job for the worker."""
    return {"job_id": ping.delay().id}


@app.get("/ping/{job_id}")
def get_ping(job_id: str) -> dict[str, str | None]:
    """Show the job's state. An unknown job id also shows as PENDING."""
    job = celery_app.AsyncResult(job_id)
    return {"state": job.state, "result": job.result if job.successful() else None}
