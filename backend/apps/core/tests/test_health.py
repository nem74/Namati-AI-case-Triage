"""Tests for the health page."""

import pytest
from django.test import Client

from apps.core import views


@pytest.mark.parametrize(
    ("database_ok", "redis_ok", "status_code"),
    [(True, True, 200), (False, True, 503), (True, False, 503)],
)
def test_health(
    monkeypatch: pytest.MonkeyPatch,
    client: Client,
    database_ok: bool,
    redis_ok: bool,
    status_code: int,
) -> None:
    monkeypatch.setattr(views, "check_database", lambda: database_ok)
    monkeypatch.setattr(views, "check_redis", lambda: redis_ok)

    response = client.get("/health")

    assert response.status_code == status_code
    assert response.json() == {
        "status": "ok" if status_code == 200 else "error",
        "database": "ok" if database_ok else "error",
        "redis": "ok" if redis_ok else "error",
    }
