"""Settings, read from environment variables set in infra/docker-compose.yml."""

import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://triage:localdev@localhost:5432/triage")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
