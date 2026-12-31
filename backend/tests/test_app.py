import pytest
from fastapi.testclient import TestClient

from app import main
from app.worker import ping

client = TestClient(main.app)


@pytest.mark.parametrize(
    ("database_ok", "redis_ok", "status_code"),
    [(True, True, 200), (False, True, 503), (True, False, 503)],
)
def test_health(monkeypatch, database_ok, redis_ok, status_code):
    monkeypatch.setattr(main, "check_database", lambda: database_ok)
    monkeypatch.setattr(main, "check_redis", lambda: redis_ok)

    response = client.get("/health")

    assert response.status_code == status_code
    assert response.json() == {
        "status": "ok" if status_code == 200 else "error",
        "database": "ok" if database_ok else "error",
        "redis": "ok" if redis_ok else "error",
    }


def test_ping_job():
    assert ping() == "pong"
