"""Tests for the core background jobs."""

from apps.core.tasks import ping


def test_ping_job() -> None:
    assert ping() == "pong"
