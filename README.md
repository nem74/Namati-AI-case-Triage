# Namati AI Case Triage

## Run it locally

You need Docker with Docker Compose. From the root of the repo:

```bash
docker compose -f infra/docker-compose.yml up --build
```

This starts the database (Postgres), Redis, the backend and the worker. Press `Ctrl+C` to stop.

The defaults work without any setup. To change the port or database login, run `cp .env.example infra/.env` and edit `infra/.env`. If you change the login after the first run, [reset the database](#reset-the-database) too.

## Check that it works

Open <http://localhost:8000/health>. You should see:

```json
{"status": "ok", "database": "ok", "redis": "ok"}
```

Then run the sample background job from a second terminal:

```bash
curl -X POST http://localhost:8000/ping
```

Copy the `job_id` from the reply and look up the result:

```bash
curl http://localhost:8000/ping/<job_id>
```

You should see `{"state": "SUCCESS", "result": "pong"}`. You can also try both from <http://localhost:8000/docs>.

## Project layout

| Path | What it holds |
| --- | --- |
| `backend/` | FastAPI backend, Celery worker and tests |
| `infra/` | Docker Compose setup for local development |
| `.env.example` | Settings you can change locally |
| `.github/workflows/` | Checks that run on every push and pull request |

## Run the checks yourself

Use Python 3.12 or newer:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
ruff check .
pytest
```

## Reset the database

This deletes all local data:

```bash
docker compose -f infra/docker-compose.yml down --volumes
```

## Licence

Apache 2.0. See [LICENSE](LICENSE).
