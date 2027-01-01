# Namati AI Case Triage

An offline-first app that helps community paralegals see which cases need attention first. Built for the Namati brief of the ATF AI Challenge.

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

You should see `{"state": "SUCCESS", "result": "pong"}`.

## Project layout

| Path | What it holds |
| --- | --- |
| `backend/` | Django backend, Celery worker and tests |
| `frontend/` | React and TypeScript frontend, built with Vite |
| `infra/` | Docker Compose setup for local development |
| `docs/` | Shared contracts and allowed dependencies |
| `eval/` | Synthetic golden cases and evaluation reports |
| `.env.example` | Settings you can change locally |
| `.github/workflows/` | Checks that run on every push and pull request |

## Run without Docker

You need Python 3.12 or newer and Postgres. `/health` and `/ping` also need Redis.

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

Create `backend/.env` from the last section of [.env.example](.env.example): remove the `# ` in front of each line and fill in your own values. Then:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Sign in at <http://localhost:8000/admin/>.

## Run the checks yourself

After the setup above, from `backend/` with the virtual environment active:

```bash
ruff check .
ruff format --check .
mypy .
pytest
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```

Open <http://localhost:5173>.

## Reset the database

This deletes all local data:

```bash
docker compose -f infra/docker-compose.yml down --volumes
```

## How we work

See [CONTRIBUTING.md](CONTRIBUTING.md) for branches, pull requests and reviews.

## Licence

Apache 2.0. See [LICENSE](LICENSE).
